"""Deterministic, offline navigation for bibliographic records.

A title/abstract classification is not a reviewed research finding. We retain only
our own short topic descriptions and provenance, never the source abstract.
"""
from __future__ import annotations

from datetime import date
from html import escape
import json
from pathlib import Path
import re
import unicodedata

POLICY = "catalog-topics/1"
BEGIN = "<!-- catalog-discovery:begin -->"
END = "<!-- catalog-discovery:end -->"
TOPIC_INDEX = "catalog/topic_index.md"

# Stable identifiers match existing concept pages except for NEW_CONCEPTS.
# User-facing labels and aliases are purpose-written, not extracted abstract text.
# Patterns are deliberately narrow. Title evidence outranks repeated abstract mentions.
# (label, map, aliases, evidence patterns)
TOPICS = {
    "game-development": ("Game development", "coding-agents", "game engineering playable game gameplay game systems game testing 3D games", r"\b(?:game development|game requirements|game projects?|game systems?|game engines?|video games?|3d games?|2d games?|playable games?|board games?|gameagentbench|grace bench)\b"),
    "animation-and-video": ("Animation and video production", "coding-agents", "animation video editing motion graphics visual quality rendering", r"\b(?:animation|video editing|video generation|motion graphics|visual effects|rendered frames|frontieranimation|ve coder)\b"),
    "formal-verification": ("Formal verification and proof", "testing-and-validation", "formal methods lean theorem prover mathematical proof model checking verified contracts", r"\b(?:formal verification|formal methods|proofs? (?:of|for|and)|proof (?:admission|generation|assistant|checking)|model checking|lean 4|lean checked|kirolean|theorem prov(?:er|ing)|symbolic verification|formal specifications?|verified (?:code|system specifications?))\b"),
    "test-optimization": ("Test suite optimization", "testing-and-validation", "test optimization test selection test prioritization regression suite test cost testing time", r"\b(?:test suite (?:optimization|selection|minimi[sz]ation|prioriti[sz]ation)|test case (?:selection|prioriti[sz]ation|minimi[sz]ation)|adaptive test selection|submodtso|test redundancy|testing cost)\b"),
    "specification-driven-development": ("Specification-driven development", "software-architecture", "requirements engineering sdd spec code consistency specification violations executable specifications design contracts", r"\b(?:specification driven|spec driven|spec decay|openspec|specification violations?|spec code contradictions?|specifications? and code|requirements engineering|changing requirements|interdependent requirements|requirement(?:s)? traceability|behavioral requirements|formal specifications?)\b"),
    "software-maintainability": ("Software maintainability and refactoring", "software-architecture", "refactor refactoring architecture technical debt maintainability code quality code smells code deletion", r"\b(?:maintainability|refactor(?:ing|ed|s)?|technical debt|code smells?|spaghetticodebench|spaghetti (?:code|repositories)|code deletion|delete (?:dead )?code|architecture erosion)\b"),
    "software-engineering": ("Software engineering and agent systems", "software-architecture", "software development software engineering agent systems", r"\b(?:software engineering|software development|software systems?|developer workflows?)\b"),
    "code-review": ("Code review", "evidence-and-reliability", "review agents pull request reviews code reviewer review feedback verification of fixes", r"\b(?:code review(?:ers?|ing)?|pull request review|review comments?|review findings?|agent authored pull requests?|review of agent authored|review feedback|automated review)\b"),
    "agent-governance": ("AI agent governance", "security", "authorization approval human oversight policies safety governance AI contribution license", r"\b(?:agent governance|human oversight|ai policies|ai contribution policies|permission requests?|approval (?:prompts|automated)|security review|review governance|agent (?:license|licensing)|no claude license)\b"),
    "static-analysis": ("Static analysis and code reliability", "testing-and-validation", "static analysis type checking correctness hallucinations dependencies code errors", r"\b(?:static analysis|static security analysis|type check(?:er|ing)?|code correctness|code hallucination|package hallucination|program selection|code error detection|code reliability|compiler bug detection)\b"),
    "coding-agents": ("Coding agents", "coding-agents", "software agents code generation programming agents autonomous coding", r"\b(?:coding agents?|code agents?|software engineering agents?|programming agents?|code generation|agentic coding|llm assisted coding|ai assisted programming|ai assisted software|swe bench|software agents?|code chat agent|ai assisted development)\b"),
    "agent-orchestration": ("Agent orchestration", "agent-evolution", "multi agent coordination agent coordination agent collaboration multi agent orchestration distributed agents", r"\b(?:multi agent|multiagent|agent orchestration|agent coordination|agent collaboration|cooperat(?:ion|ive) agents|agent swarms?|fleet of agents)\b"),
    "task-planning": ("Task planning", "software-architecture", "dependency aware scheduling dependency graph planning task decomposition critical path blocked tasks", r"\b(?:task planning|task decomposition|task dependenc(?:y|ies)|dependency aware|readiness aware|dependency links|plan execution|plan guided|critical path|work allocation|task scheduling)\b"),
    "parallelism": ("Parallelism and concurrency", "agent-evolution", "parallel coding concurrent sessions multiple agents merge conflict concurrency", r"\b(?:parallel (?:agents|coding|execution|sessions)|concurren(?:cy|t sessions|t execution|t tasks)|multiple sessions|merge conflicts?|asynchronous agents?|fleets of (?:claude|agents?))\b"),
    "agent-communication": ("Agent communication", "agent-evolution", "handoff agent messages communication coordination delegation", r"\b(?:agent communication|inter agent communication|message passing|agent handoff|handoffs|agent delegation|coordination protocol|information sharing|agent disclosures?)\b"),
    "agent-roles": ("Agent roles", "agent-evolution", "roles division of labor responsibility agent specialization", r"\b(?:role allocation|agent roles?|role merging|role based|agent speciali[sz]ation|roles and responsibilities|division of labo[u]?r)\b"),
    "architecture-design": ("Software architecture", "software-architecture", "architecture engineering system design modules boundaries contracts component design", r"\b(?:software architecture|reference architectures?|architectural (?:design|boundaries|granularity)|module boundaries|system architecture|architecture analysis|component contracts?|design blueprints?)\b"),
    "repository-context": ("Repository context", "coding-agents", "repository retrieval context codebase impact analysis stale context", r"\b(?:repository context|repository aware|codebase (?:analysis|context|retrieval)|code retrieval|code impact analysis|repository retrieval|stale (?:repository|context|documentation)|outdated (?:repository|information)|code documentation inconsistency|heterogeneous information sources)\b"),
    "debugging": ("Debugging and repair", "coding-agents", "program repair debugging bug fixing bug reproduction root cause localization", r"\b(?:program repair|code repair|bug fix(?:ing|es)?|debugg(?:ing|er)|bug reproduction|root cause (?:analysis|localization|diagnosis)|fault diagnosis|defect prediction|bug finding)\b"),
    "self-evolution": ("Agent self-improvement", "agent-evolution", "recursive self improvement self evolving agents continual learning agent evolution rsi", r"\b(?:self improv(?:ement|ing)|self evolv(?:ing|ution)|recursive self|agent evolution|harness evolution|rsi bench|rsibench|skill policy co evolution|self deterioration)\b"),
    "prompt-optimization": ("Prompt optimization", "agent-evolution", "prompt engineering instructions prompt tuning prompt framing", r"\b(?:prompt optimization|prompt tuning|prompt engineering|prompt framing|prompt transfer|prompt construction|instruction compliance|behavioral instruction artifacts?)\b"),
    "workflow-optimization": ("Workflow optimization", "agent-evolution", "agent harness agentic sdlc software factory lifecycle execution cost token efficiency workflow", r"\b(?:agent harness(?:es)?|harnesses for|harness transferability|agentic workflow|software factory|ai native sdlc|software development lifecycle|workflow optimization|token efficiency|agent workflow|agentic systems|agentic workflows|coding agent harness(?:es)?|cost aware coordination)\b"),
    "agent-skills": ("Agent skills", "agent-evolution", "skill selection skill library skill discovery SKILL.md reusable skill", r"\b(?:agent skills?|skill libraries|skill library|skill selection|skill applicability|skill evolution|skill licensing|skill using|skill lock in|skills from|skills licensed|skills leave|skillspector|skillskepticbench)\b"),
    "long-term-memory": ("Long-term agent memory", "knowledge-and-memory", "durable memory stored records experience memory persistent state lessons", r"\b(?:long term memory|persistent memory|agent memory|stored records|memory for (?:coding|agents)|experience memory|mutation memory|memory rule|memory retention|memory retirement|dynamic memory)\b"),
    "context-window": ("Context management", "knowledge-and-memory", "context window compaction compression context budget prefix caching", r"\b(?:context window|context compression|context compaction|context management|context edit|prefix caching|context budget|context retention|context dilution)\b"),
    "memory-evaluation": ("Memory evaluation", "knowledge-and-memory", "memory reliability memory quality recall evidence retention", r"\b(?:memory evaluation|memory reliability|evidence retention|memory accuracy|memory contamination|memory staleness|evidence gated memory)\b"),
    "retrieval-augmented-generation": ("Retrieval-augmented generation", "rag-and-retrieval", "rag document search evidence retrieval retrieval grounded", r"\b(?:retrieval augmented generation|rag pipeline|rag based|rag systems?|retrieval based generation)\b"),
    "knowledge-graph": ("Knowledge graphs", "knowledge-and-memory", "knowledge graph semantic graph ontology graph reasoning", r"\b(?:knowledge graphs?|semantic graphs?|ontolog(?:y|ies) grounded|ontology based)\b"),
    "claim-verification": ("Claim and evidence verification", "evidence-and-reliability", "evidence checking verification evidence receipts soundness verifier", r"\b(?:claim verification|assertion judgment|verifier (?:soundness|signals?|quality)|evidence based|evidence grounded|verification loops?|verifier gated|proof admission|test oracles?|validation oracles?|verified evidence)\b"),
    "llm-as-judge": ("LLM-as-a-judge", "evidence-and-reliability", "model judge grader evaluation grading judge reliability", r"\b(?:llm as a judge|llm based judges?|model(?:s)? as (?:a )?judge|judge bias|judging|grader faithfulness|llm judge|judge accuracy|judge reliability)\b"),
    "benchmarks": ("Agent and LLM benchmarks", "testing-and-validation", "benchmark benchmark evaluation evaluation dataset test corpus", r"\b(?:benchmark(?:s|ing)?|evaluation suite|evaluation dataset|scored executable checks|held out tasks)\b"),
    "evaluation-metrics": ("Evaluation metrics", "testing-and-validation", "metrics measurement cost quality performance evaluation audit", r"\b(?:evaluation metrics|measurement audit|metric(?:s)? for evaluation|evaluation quality|measurement (?:of|and) (?:quality|performance)|score calibration)\b"),
    "comparison-and-reproducibility": ("Experiment reproducibility", "testing-and-validation", "reproducible benchmarks controlled experiments comparison reproducibility", r"\b(?:reproducib(?:ility|le)|controlled comparison|controlled experiment|paired trials|counterfactual study|benchmark comparisons|evidence chain|browser based evaluation)\b"),
    "long-horizon-development": ("Long-horizon development", "software-architecture", "long horizon long running autonomous long lived session cumulative requirements maintenance", r"\b(?:long horizon|long lived|long running|long term software|multi day|cumulative requirements|changing (?:game )?requirements|persistent intelligence|autonomous loop)\b"),
    "unit-testing": ("Unit testing", "testing-and-validation", "unit test generated tests assertions test generation test correctness", r"\b(?:unit tests?|unit testing|test generation|generated tests?|test execution feedback|test assertions?|test coverage)\b"),
    "mutation-testing": ("Mutation testing", "testing-and-validation", "mutation test mutant kill mutation score strong assertions", r"\b(?:mutation testing|mutation score|kill(?:ing)? mutants?|mutation study|mutant detection|mutants? killed)\b"),
    "regression-testing": ("Regression testing", "testing-and-validation", "regression test regression recovery differential testing compatibility", r"\b(?:regression testing|regression tests?|regression recovery|differential testing|differential conformance|compatibility testing|regression suite)\b"),
    "acceptance-testing": ("Acceptance testing", "testing-and-validation", "integration test end to end verification acceptance gate functional testing", r"\b(?:acceptance test|integration test|integration checks|end to end (?:tasks|test|application)|functional testing|functional bugs|complete requirement|quality gate|automated checks)\b"),
    "stateful-tool-use": ("Stateful tool use", "coding-agents", "tool calls tool using agents external state tool workflow", r"\b(?:tool use|tool using|tool calls?|tool invocation|function calling|action execution|stateful agents?)\b"),
    "tool-evaluation": ("Tool evaluation", "testing-and-validation", "MCP tool benchmark model context protocol tool contract", r"\b(?:model context protocol|mcp (?:tool|server|application)|agent tools?|tool evolution|tool contract|tool (?:evaluation|benchmark|schema)|tool applicability)\b"),
    "tool-sandboxing": ("Tool sandboxing and authorization", "security", "authorization agent isolation permissions safety guard sandbox", r"\b(?:sandbox(?:ing)?|tool permissions|authorization|access approval|agent isolation|trust boundary|execution integrity|safety enforcement|least privilege|guardrails?)\b"),
    "prompt-injection": ("Prompt injection and agent security", "security", "prompt injection untrusted content agent security", r"\b(?:prompt injection|prompt infection|agent security|security controls? for agent|indirect injection)\b"),
    "observability": ("Agent observability", "evidence-and-reliability", "execution traces logs telemetry evidence incident failure attribution", r"\b(?:observability|execution traces?|agent logs?|telemetry|incident forensics|failure attribution|trace retention|log based|root cause analysis|performance diagnosis)\b"),
    "fault-recovery": ("Fault recovery", "coding-agents", "failure recovery rollback restart retry checkpoint", r"\b(?:fault recovery|failure recovery|regression recovery|recovery framework|checkpoint(?:s|ing)?|rollback|restart|recover remember|partial success)\b"),
    "file-system-durability": ("File-system durability", "evidence-and-reliability", "file system state persistent artifacts transactions durability", r"\b(?:file systems?|file system state|transactional processing|artifact chain|persistent artifacts|atomic writes|durability)\b"),
}

NEW_CONCEPTS = {
    "game-development", "animation-and-video", "formal-verification", "test-optimization",
    "specification-driven-development", "software-maintainability", "software-engineering",
    "code-review", "agent-governance", "static-analysis",
}
MAPS = tuple(sorted({t[1] for t in TOPICS.values()}))


def normalize(text: str) -> str:
    return re.sub(r"[\W_]+", " ", unicodedata.normalize("NFKC", text).casefold()).strip()


def classify(title: str, abstract: str = "", version: str = "") -> dict:
    """Return scoped, deterministic navigation: 1–5 tags, study-kind and no numeric claims."""
    t, a = normalize(title), normalize(abstract)
    scored = []
    for key, (_, _, _, pattern) in TOPICS.items():
        title_hits = len(re.findall(pattern, t))
        abstract_hits = len(re.findall(pattern, a))
        if title_hits or abstract_hits:
            # Keep general SE and coding-agent labels below a specific title signal.
            score = 10 * bool(title_hits) + min(abstract_hits, 3) * 2
            if key == "software-engineering":
                score = min(score, 2)
            if key == "coding-agents":
                score = min(score, 6)
            scored.append((score, key))
    scored.sort(key=lambda x: (-x[0], x[1]))
    keys = [k for score, k in scored if score >= 2][:5] or ["software-engineering"]
    basis = "title_and_pinned_abstract" if abstract else "title_only"
    # Classify research format, not a purported outcome. A paper can be relevant
    # to a topic without claiming to have solved it.
    if re.search(r"\b(?:survey|systematic literature review|mapping study|scoping review|taxonomy)\b", t):
        kind = "survey or taxonomy"
    elif re.search(r"\b(?:benchmark|benchmarks|benchmarking|dataset|testbed|benchmark suite)\b", t) or re.search(r"\b(?:introduce|present|propose) (?:a |an |the |our )?(?:new )?(?:benchmark|dataset|testbed)\b", a):
        kind = "benchmark or dataset"
    elif re.search(r"\b(?:empirical study|controlled study|case study|field study|measurement study|experiment)\b", t):
        kind = "empirical investigation"
    elif re.search(r"\b(?:framework|workflow|methodology|architecture|tool|system|protocol|approach)\b", t):
        kind = "method or system"
    else:
        kind = "research paper"
    labels = [TOPICS[k][0].lower() for k in keys]
    synopsis = f"A {kind} indexed for {', '.join(labels)}."
    if basis == "title_only":
        synopsis += " Title-only navigation; the pinned abstract still needs checking."
    else:
        synopsis += " Topic synopsis based on the title and abstract; findings await review."
    return {"policy": POLICY, "basis": basis, "version": version,
            "concepts": keys, "study_kind": kind, "synopsis": synopsis}


def search_terms(concepts: list[str]) -> str:
    return " ".join(TOPICS[key][0] + " " + TOPICS[key][2] for key in concepts if key in TOPICS)


def apply(record: dict, nav: dict) -> dict:
    """Enrich only discovery records; preserve any existing editorial summary/status."""
    if record.get("review_status") != "catalog_import_only":
        return record
    result = dict(record)
    result["concepts"] = list(nav["concepts"])
    result["navigation"] = {key: value for key, value in nav.items() if key != "concepts"}
    # A topic synopsis is deliberately not copied into a reviewed findings field.
    # Existing summary_en remains untouched; search reads navigation separately.
    return result


def editorial_note(note: str, abstract: str) -> str:
    """Accept a short author-written discovery note, not a quotation or a review."""
    note = note.strip()
    if not abstract or not 5 <= len(note.split()) <= 40 or "\n" in note or "\r" in note:
        raise ValueError("An editorial discovery note must be 5–40 words based on the pinned abstract")
    if re.search(r"https?://|<[^>]+>|!\[|\]\(", note):
        raise ValueError("Editorial notes must contain plain text, not markup or remote links")
    words, candidate = normalize(abstract).split(), normalize(note).split()
    grams = {tuple(words[i:i + 12]) for i in range(len(words) - 11)}
    if any(tuple(candidate[i:i + 12]) in grams for i in range(len(candidate) - 11)):
        raise ValueError("Editorial note copies too much consecutive text from the source abstract")
    return note


def edge(record: dict, concept: str) -> dict:
    nav = record["navigation"]
    return {"source": "arxiv:" + record["arxiv_id"], "target": "concept:" + concept,
            "relation": "about_topic", "evidence": nav["basis"] + "_classification_v1",
            "confidence": "heuristic"}


def markdown(text: str) -> str:
    return re.sub(r"([\\`*_\[\]])", r"\\\1", escape(text, quote=False))


def discovery_line(record: dict, prefix: str = "../sources/") -> str:
    return f"- [{markdown(record['title'])}]({prefix}arxiv-{record['arxiv_id']}.md) · `{record['review_status']}`"


def replace_section(body: str, section: str) -> str:
    """Replace generated sections without altering reviewed editorial content."""
    if body.count(BEGIN) != body.count(END) or body.count(BEGIN) > 1:
        raise ValueError("Invalid managed catalog-discovery section")
    block = f"{BEGIN}\n{section.rstrip()}\n{END}"
    if BEGIN in body:
        start, rest = body.split(BEGIN, 1)
        _, end = rest.split(END, 1)
        return start + block + end
    return body.rstrip() + "\n\n" + block + "\n"


def card_discovery(card: str, record: dict) -> str:
    nav = record["navigation"]
    topics = ", ".join(f"[{TOPICS[k][0]}](../concepts/{k}.md)" for k in record["concepts"])
    section = ("## Discovery notes (not a research review)\n\n"
               f"**Topics.** {topics}\n\n"
               f"**Topic synopsis.** {markdown(nav['synopsis'])}\n\n"
               + (f"**Abstract-level editorial note.** {markdown(nav['editorial_synopsis'])}\n\n" if nav.get("editorial_synopsis") else "")
               +
               f"**Classification.** `{nav['policy']}` / `{nav['basis']}` · [{nav['version']}]({record['url']}). "
               "These are navigation labels, not verified claims.\n")
    return replace_section(card, section)


def render_index(records: list[dict]) -> str:
    lines = ["# Catalog discovery by topic", "", "Generated from `papers.jsonl` by `catalog-topics/1`. "
             "Entries below are bibliographic records, not reviewed findings. Topics are heuristic; open the pinned source before citing a result. "
             "A paper can appear under more than one topic.", ""]
    candidate = [r for r in records if r.get("review_status") == "catalog_import_only" and r.get("navigation")]
    lines += [f"**Discovery coverage:** {len(candidate)} catalog-only papers; "
              f"{sum(r['navigation']['basis'] == 'title_and_pinned_abstract' for r in candidate)} classified with pinned abstracts.", ""]
    for key, (label, _, _, _) in sorted(TOPICS.items()):
        rows = [r for r in candidate if key in r.get("concepts", [])]
        if not rows:
            continue
        lines += [f"## {key}", "", f"[{label}](../concepts/{key}.md) · {len(rows)} catalog entries", ""]
        lines.extend(discovery_line(r) for r in sorted(rows, key=lambda x: x["arxiv_id"], reverse=True))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def map_section(records: list[dict], map_name: str) -> str:
    rows = [r for r in records if r.get("review_status") == "catalog_import_only" and r.get("navigation")
            and any(TOPICS.get(k, (None, None))[1] == map_name for k in r.get("concepts", []))]
    lines = ["## Catalog discovery (awaits review)", "", "Heuristic navigation, not a synthesis or citation claim. See the [complete topic discovery index](../catalog/topic_index.md).", "", f"{len(rows)} catalog entries related to this map:", ""]
    lines.extend(discovery_line(r) for r in sorted(rows, key=lambda x: x["arxiv_id"], reverse=True))
    return "\n".join(lines)


def navigation_updates(wiki: Path, records: list[dict]) -> dict[Path, str]:
    updates = {wiki / TOPIC_INDEX: render_index(records)}
    for name in MAPS:
        path = wiki / "maps" / (name + ".md")
        updates[path] = replace_section(path.read_text(encoding="utf-8"), map_section(records, name))
    return updates


def new_concept_page(key: str) -> str:
    label, _, aliases, _ = TOPICS[key]
    return (f"---\ntype: concept\ntitle: {json.dumps(label)}\ncreated: {date.today().isoformat()}\n"
            'tags: ["discovery-topic"]\n---\n\n# ' + label + "\n\n"
            f"**Discovery scope.** {aliases}. This page is for navigation, not a reviewed evidence synthesis.\n\n"
            f"[Catalog discovery entries](../catalog/topic_index.md#{key}).\n")
