"""Offline regression tests for catalog ingestion, navigation and integrity."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1]
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))
import catalog_integrity as integrity
import topic_index as topic


class CatalogIndexTests(unittest.TestCase):
    def test_exact_title_and_abstract_classification(self):
        nav = topic.classify("Evaluating Coding Agents under Changing Game Requirements",
                             "We measure playable games under successive requirements using executable checks.", "2612.01001v1")
        self.assertIn("game-development", nav["concepts"])
        self.assertIn("long-horizon-development", nav["concepts"])
        self.assertEqual(nav["basis"], "title_and_pinned_abstract")
        first = topic.classify("An unrelated title", "", "2612.01001v1")
        self.assertEqual(first["basis"], "title_only")
        self.assertEqual(first["concepts"], ["software-engineering"])
        self.assertNotIn("game-development", topic.classify("Safety games for software authorization", "A formal verification study.")["concepts"])
        with self.assertRaises(ValueError):
            topic.editorial_note("This synthetic abstract includes twelve consecutive words that should not be reproduced literally.", "This synthetic abstract includes twelve consecutive words that should not be reproduced literally.")
        self.assertEqual(nav, topic.classify("Evaluating Coding Agents under Changing Game Requirements",
                                            "We measure playable games under successive requirements using executable checks.", "2612.01001v1"))

    def test_real_catalog_integrity(self):
        self.assertEqual(integrity.catalog_errors(SKILL / "wiki"), [])

    def search(self, query, script=None):
        return json.loads(subprocess.check_output([sys.executable, str(script or SCRIPTS / "search.py"), query, "--limit", "100", "--json"], text=True))

    def test_search_relevance_and_exact_versions(self):
        cases = {
            "game development": {"2612.41291", "2612.34164", "2612.28293"},
            "animation video": {"2612.33372", "2612.36125"},
            "formal verification": {"2612.33911"},
            "test optimization": {"2612.33797"},
            "refactor": {"2612.25624"},
            "dependency aware scheduling": {"2612.29455"},
            "code review": {"2612.00862"},
            "agent coordination": {"2612.36225"},
        }
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertTrue(expected <= {r["arxiv_id"] for r in self.search(query)})
        self.assertEqual(self.search("2612.36125v2")[0]["version"], "2612.36125v2")
        self.assertEqual(self.search("2612.36125v999"), [])
        self.assertEqual(self.search("qqz-no-such-topic-x9"), [])
        self.assertEqual(self.search("3DGameAgentBench")[0]["arxiv_id"], "2612.41291")

    def test_reviewed_records_and_editorial_text_untouched(self):
        reviewed = {"arxiv_id": "2612.01001", "review_status": "fulltext_reviewed", "concepts": ["coding-agents"], "summary_en": "Review evidence"}
        self.assertEqual(topic.apply(reviewed, topic.classify("game development")), reviewed)
        body = "# Reviewed evidence\n\nExisting finding.\n"
        first = topic.replace_section(body, "Generated discovery")
        self.assertEqual(topic.replace_section(first, "Generated discovery"), first)
        self.assertTrue(first.startswith(body))
        with self.assertRaises(ValueError):
            topic.replace_section(topic.BEGIN + " broken", "generated")

    def test_negative_graph_index_and_version_controls(self):
        with tempfile.TemporaryDirectory() as tmp:
            wiki = Path(tmp) / "wiki"
            shutil.copytree(SKILL / "wiki", wiki)
            n = wiki / "graph/nodes.jsonl"
            rows = integrity.jsonl(n); remove = next(e["source"] for e in integrity.jsonl(wiki / "graph/edges.jsonl") if e["relation"] == "editorial_synthesis_of")
            n.write_text("".join(json.dumps(x) + "\n" for x in rows if x["id"] != remove))
            p = wiki / "catalog/topic_index.md"; p.write_text(p.read_text() + "\nStale extra line.\n")
            c = wiki / "catalog/papers.jsonl"; catalog = integrity.jsonl(c); target = next(x for x in catalog if x.get("navigation")); target["navigation"]["version"] = target["arxiv_id"] + "v999"; catalog.append(catalog[0]); c.write_text("".join(json.dumps(x) + "\n" for x in catalog))
            reports = "\n".join(message for _, message in integrity.catalog_errors(wiki))
            for expected in ["dangling source", "stale or absent generated discovery index/map", "invalid or incomplete discovery classification", "duplicate arXiv IDs"]:
                self.assertIn(expected, reports)

    def test_pinned_atom_metadata_and_ephemeral_abstract(self):
        import ingest
        from types import SimpleNamespace
        feed = """<feed xmlns="http://www.w3.org/2005/Atom"><entry>
        <id>https://arxiv.org/abs/2612.99999v2</id><title>Fixture title</title>
        <author><name>Test Author</name></author><category term="cs.SE" />
        <published>2026-12-25T00:00:00Z</published><updated>2026-12-26T00:00:00Z</updated>
        <summary>A temporary abstract goes here.</summary></entry></feed>"""
        html = '<a title="Rights to this article" href="https://creativecommons.org/licenses/by/4.0/">License</a>'
        with patch.object(ingest, "fetch", side_effect=[SimpleNamespace(content=feed.encode()), SimpleNamespace(text=html)]):
            meta, abstract = ingest.read_record("2612.99999", "v2")
        self.assertEqual(meta["version"], "2612.99999v2")
        self.assertEqual(abstract, "A temporary abstract goes here.")
        self.assertNotIn("abstract", meta)
        self.assertEqual(meta["license_url"], "https://creativecommons.org/licenses/by/4.0/")
        with patch.object(ingest, "fetch", return_value=SimpleNamespace(content=feed.encode())):
            with self.assertRaises(ValueError):
                ingest.read_record("2612.99999", "v1")

    def test_offline_import_preserves_status_and_graph(self):
        # Import using the maintained entry point, with only the external metadata
        # retrieval replaced by a synthetic, versioned record. Nothing hits the network.
        import ingest
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "skill"
            shutil.copytree(SKILL, root, ignore=shutil.ignore_patterns("__pycache__"))
            wiki = root / "wiki"
            aid = "2612.99999"; version = aid + "v1"; meta = dict(arxiv_id=aid, version=version, title="Game development acceptance testing", authors=["Test Author"], url="https://arxiv.org/abs/" + version, source_url="https://arxiv.org/pdf/" + version, license_url=None, categories=["cs.SE"], published="2026-12-25T00:00:00Z", updated="2026-12-25T00:00:00Z")
            with patch.object(ingest, "WIKI", wiki), patch.object(ingest, "CATALOG", wiki / "catalog/papers.jsonl"), patch.object(ingest, "read_record", return_value=(meta, "A playable game requires acceptance tests.")):
                text = ingest.ingest(aid, "v1", "This study evaluates acceptance criteria for interactive software.")
                self.assertIn("Added", text)
                self.assertIn("Already catalogued", ingest.ingest(aid, "v1"))
            self.assertEqual(integrity.catalog_errors(wiki), [])
            matches = self.search(version, root / "scripts/search.py")
            self.assertEqual(matches[0]["status"], "catalog_import_only")
            self.assertIn("Abstract-level editorial note.", (wiki / "sources" / f"arxiv-{aid}.md").read_text())
            self.assertTrue(any(x["arxiv_id"] == aid for x in self.search("game development", root / "scripts/search.py")))
            self.assertNotIn("A playable game requires acceptance tests.", (wiki / "sources" / f"arxiv-{aid}.md").read_text())


if __name__ == "__main__":
    unittest.main()
