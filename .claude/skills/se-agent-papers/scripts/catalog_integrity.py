"""Validate bibliographic and graph invariants independently of the importer."""
from collections import Counter
import json
from pathlib import Path
import re
import unicodedata

import topic_index


def jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def title_key(title: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKC", title).casefold() if c.isalnum())


def catalog_errors(wiki: Path) -> list[tuple[Path, str]]:
    errors = []
    def issue(path, message):
        errors.append((path, message))
    try:
        catalog = wiki / "catalog/papers.jsonl"
        data = jsonl(catalog)
        nodes_path, edges_path = wiki / "graph/nodes.jsonl", wiki / "graph/edges.jsonl"
        nodes, edges = jsonl(nodes_path), jsonl(edges_path)
        ids = [row["arxiv_id"] for row in data]
        if len(set(ids)) != len(ids):
            issue(catalog, "duplicate arXiv IDs")
        titles = [title_key(row["title"]) for row in data]
        if len(set(titles)) != len(titles):
            issue(catalog, "duplicate normalized publication title")
        known = set(ids)
        index_path = wiki / "index.md"
        index = index_path.read_text(encoding="utf-8")
        if "(catalog/topic_index.md)" not in index:
            issue(index_path, "missing topic discovery link")
        index_ids = Counter(re.findall(r"\]\(sources/arxiv-(\d{4}\.\d+)\.md\)", index))
        if any(n != 1 for n in index_ids.values()) or set(index_ids) != known:
            issue(index_path, "paper index coverage/uniqueness mismatch")
        for directory, pattern, extract in [
            ("sources", "arxiv-*.md", lambda p: p.stem.removeprefix("arxiv-")),
            ("raw/metadata", "*.metadata.json", lambda p: p.name.removesuffix(".metadata.json")),
            ("raw/papers", "*.md", lambda p: p.stem),
        ]:
            actual = {extract(p) for p in (wiki / directory).glob(pattern)}
            if actual != known:
                issue(wiki / directory, f"missing={sorted(known-actual)} orphan={sorted(actual-known)}")
        counts = json.loads((wiki / "catalog/review_progress.json").read_text(encoding="utf-8"))
        real = Counter(row["review_status"] for row in data)
        if counts.get("total") != len(data) or any(counts.get(k, 0) != n for k, n in real.items()) or any(k != "total" and real[k] != n for k, n in counts.items()):
            issue(wiki / "catalog/review_progress.json", "review totals differ from catalog")
        node_ids = [node["id"] for node in nodes]
        node_set = set(node_ids)
        if len(node_set) != len(node_ids):
            issue(nodes_path, "duplicate graph node ID")
        paper_nodes = {n["id"].removeprefix("arxiv:") for n in nodes if n["id"].startswith("arxiv:") and n["type"] == "paper"}
        if paper_nodes != known:
            issue(nodes_path, "paper nodes do not match catalog IDs")
        catalog_by_id = {row["arxiv_id"]: row for row in data}
        for n in nodes:
            if n["id"].startswith("arxiv:"):
                row = catalog_by_id.get(n["id"].removeprefix("arxiv:"))
                if n["type"] != "paper" or not row or n.get("title") != row["title"]:
                    issue(nodes_path, f"paper node identity mismatch {n['id']}")
            elif n["id"].startswith(("concept:", "entity:")):
                namespace, slug = n["id"].split(":", 1)
                folder = "concepts" if namespace == "concept" else "entities"
                if not (wiki / folder / (slug + ".md")).is_file():
                    issue(nodes_path, f"missing page for {n['id']}")
        edge_keys = [(e["source"], e["target"], e["relation"]) for e in edges]
        if len(set(edge_keys)) != len(edge_keys):
            issue(edges_path, "duplicate graph edge")
        for e in edges:
            for k in ("source", "target"):
                if e[k] not in node_set:
                    issue(edges_path, f"dangling {k} {e[k]} in {e['relation']}")
        topic_edges = {}
        for e in edges:
            if e["relation"] == "about_topic":
                topic_edges.setdefault(e["source"], []).append(e)
        for row in data:
            aid = row["arxiv_id"]
            meta_path = wiki / "raw/metadata" / f"{aid}.metadata.json"
            card_path = wiki / "sources" / f"arxiv-{aid}.md"
            if not meta_path.is_file() or not card_path.is_file():
                continue
            meta = json.loads(meta_path.read_text(encoding="utf-8")); version = meta.get("version", "")
            if not re.fullmatch(re.escape(aid) + r"v[1-9]\d*", version) or meta.get("arxiv_id") != aid:
                issue(meta_path, "invalid pinned version or arXiv ID")
            if row.get("review_status") != "catalog_import_only":
                continue  # preserve earlier audited version/report conventions
            text = card_path.read_text(encoding="utf-8")
            front = text.split("\n---\n", 1)[0]
            if 'review_status: "catalog_import_only"' not in front or 'full_text_reviewed: false' not in front:
                issue(card_path, "catalog-only record claims another review status")
            nav = row.get("navigation", {})
            concepts = row.get("concepts", [])
            if (not concepts or len(concepts) != len(set(concepts)) or any(k not in topic_index.TOPICS for k in concepts)
                    or nav.get("policy") != topic_index.POLICY or nav.get("basis") not in ("title_only", "title_and_pinned_abstract")
                    or nav.get("version") != version or not nav.get("synopsis")):
                issue(catalog, f"invalid or incomplete discovery classification for {aid}")
                continue
            if row["title"] != meta.get("title") or row["url"] != meta.get("url") or row["url"] != "https://arxiv.org/abs/" + version:
                issue(meta_path, "catalog-only title or pinned URL differs from metadata")
            expected = [topic_index.edge(row, key) for key in concepts]
            actual = topic_edges.get("arxiv:" + aid, [])
            if sorted(actual, key=lambda e: e["target"]) != sorted(expected, key=lambda e: e["target"]):
                issue(edges_path, f"discovery edge mismatch for {aid}")
            if text.count(topic_index.BEGIN) != 1 or text.count(topic_index.END) != 1 or topic_index.card_discovery(text, row) != text:
                issue(card_path, "missing or stale managed discovery section")
        # Verify exact managed map/index output. Existing narrative is not regenerated.
        for path, expected in topic_index.navigation_updates(wiki, data).items():
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                issue(path, "stale or absent generated discovery index/map")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        issue(wiki, f"malformed catalog or graph data: {exc}")
    return errors
