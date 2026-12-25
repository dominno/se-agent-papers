---
type: concept
title: "Retrieval and RAG map"
created: 2026-11-19
tags: ["concept-map"]
---

# Retrieval and RAG map

**Status:** This map shows how topics in the corpus relate to one another. Its edges represent conceptual links and carry no claim of experimental causality.

## Concept map

```mermaid
flowchart TD
    C0["Retrieval-Augmented Generation (RAG)"]
    C1["Dense retrieval"]
    C2["Selective retrieval"]
    C3["Hierarchical retrieval"]
    C4["GraphRAG"]
    C5["Late interaction"]
    C0 --- C1
    C0 --- C2
    C0 --- C3
    C0 --- C4
    C0 --- C5
```

## Concepts and papers

### [Retrieval-Augmented Generation (RAG)](../concepts/retrieval-augmented-generation.md)

- [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](../sources/arxiv-1908.10084.md)
- [Dense Passage Retrieval for Open-Domain Question Answering](../sources/arxiv-2004.04906.md)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](../sources/arxiv-2005.11401.md)
- [ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction](../sources/arxiv-2112.01488.md)
- [Precise Zero-Shot Dense Retrieval without Relevance Labels](../sources/arxiv-2212.10496.md)
- [Active Retrieval Augmented Generation](../sources/arxiv-2305.06983.md)
- [Retrieval-Augmented Generation for Large Language Models: A Survey](../sources/arxiv-2312.10997.md)

### [Dense retrieval](../concepts/dense-retrieval.md)

- [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](../sources/arxiv-1908.10084.md)
- [Dense Passage Retrieval for Open-Domain Question Answering](../sources/arxiv-2004.04906.md)
- [Precise Zero-Shot Dense Retrieval without Relevance Labels](../sources/arxiv-2212.10496.md)
- [ColPali: Efficient Document Retrieval with Vision Language Models](../sources/arxiv-2407.01449.md)

### [Selective retrieval](../concepts/selective-retrieval.md)

- [Active Retrieval Augmented Generation](../sources/arxiv-2305.06983.md)
- [Repoformer: Selective Retrieval for Repository-Level Code Completion](../sources/arxiv-2403.10059.md)
- [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](../sources/arxiv-2310.11511.md)

### [Hierarchical retrieval](../concepts/hierarchical-retrieval.md)

- [MemGPT: Towards LLMs as Operating Systems](../sources/arxiv-2310.08560.md)
- [RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval](../sources/arxiv-2401.18059.md)
- [Autonomous Deep Agent](../sources/arxiv-2502.07056.md)

### [GraphRAG](../concepts/graph-rag.md)

- [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](../sources/arxiv-2404.16130.md)
- [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](../sources/arxiv-2405.14831.md)
- [LightRAG: Simple and Fast Retrieval-Augmented Generation](../sources/arxiv-2410.05779.md)

### [Late interaction](../concepts/late-interaction.md)

- [ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction](../sources/arxiv-2112.01488.md)
- [ColPali: Efficient Document Retrieval with Vision Language Models](../sources/arxiv-2407.01449.md)

<!-- catalog-discovery:begin -->
## Catalog discovery (awaits review)

Heuristic navigation, not a synthesis or citation claim. See the [complete topic discovery index](../catalog/topic_index.md).

5 catalog entries related to this map:

- [Code Review Comment Smells: Bridging Context-Aware LLM Classification and Practitioner Perspectives](../sources/arxiv-2612.37066.md) · `catalog_import_only`
- [Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems](../sources/arxiv-2612.19492.md) · `catalog_import_only`
- [Can Coding Agents Build Search Engines?](../sources/arxiv-2612.16984.md) · `catalog_import_only`
- [Agentic-Grep: Grep-Centric Context Management with Feedback-Trained Reranking for Software Issue Localization](../sources/arxiv-2612.13150.md) · `catalog_import_only`
- [Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions](../sources/arxiv-2507.05257.md) · `catalog_import_only`
<!-- catalog-discovery:end -->
