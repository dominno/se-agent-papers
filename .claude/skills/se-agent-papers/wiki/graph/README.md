# Knowledge graph metadata

In the 20 November 2026 audit, `nodes.jsonl` contained 255 publication, concept, and entity nodes. `edges.jsonl` contained 996 edges.

| Edge | Interpretation |
|---|---|
| `about_topic` | Topic assigned automatically from a paper title or catalog entry |
| `described_by` | A named method and the paper that describes it |
| `compared_thematically` | An editorial comparison between related topics |

These edges support navigation. Verified citations and experimental evidence require a separate check against the paper.

## Discovery index

`catalog-topics/1` adds `about_topic` edges for catalog-only records with `confidence: heuristic` and evidence of title/abstract classification (or explicit title-only basis). These are not citations or validated research results. [Discovery index](../catalog/topic_index.md) and the managed map sections are rebuilt as part of import. The 36 pre-existing missing finding/pattern nodes have been restored from their existing concept pages without changing their evidence edges. `wiki_lint.py` checks graph endpoints, uniqueness, catalog IDs, topic edge consistency and generated maps.
