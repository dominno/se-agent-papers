---
type: concept
title: "Evidence and reliability map"
created: 2026-11-19
tags: ["concept-map"]
---

# Evidence and reliability map

**Status:** This map shows how topics in the corpus relate to one another. Its edges represent conceptual links and carry no claim of experimental causality.

## Concept map

```mermaid
flowchart TD
    C0["Citations and supporting evidence"]
    C1["Claim verification"]
    C2["RAG evaluation"]
    C3["LLM-as-a-Judge"]
    C4["Source-grounded generation"]
    C0 --- C1
    C0 --- C2
    C0 --- C3
    C0 --- C4
```

## Concepts and papers

### [Citations and supporting evidence](../concepts/citation-grounding.md)

- [KILT: a Benchmark for Knowledge Intensive Language Tasks](../sources/arxiv-2009.02252.md)
- [Enabling Large Language Models to Generate Text with Citations](../sources/arxiv-2305.14627.md)
- [Prometheus 2: An Open Source Language Model Specialized in Evaluating Other Language Models](../sources/arxiv-2405.01535.md)
- [Fact or Fiction: Verifying Scientific Claims](../sources/arxiv-2004.14974.md)
- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](../sources/arxiv-2303.16634.md)
- [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](../sources/arxiv-2305.14251.md)
- [Chain-of-Verification Reduces Hallucination in Large Language Models](../sources/arxiv-2309.11495.md)

### [Claim verification](../concepts/claim-verification.md)

- [Debugging the Debuggers: Failure-Anchored Structured Recovery for Software Engineering Agents](../sources/arxiv-2605.08717.md)
- [TRAJDEBUG: Tracing Error Lifecycle to Identify Critical Failures in Long-Horizon Agent Trajectories](../sources/arxiv-2608.06346.md)
- [RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation](../sources/arxiv-2408.08067.md)
- [EvoSkill: Automated Skill Discovery for Multi-Agent Systems](../sources/arxiv-2603.02766.md)
- [Fact or Fiction: Verifying Scientific Claims](../sources/arxiv-2004.14974.md)
- [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](../sources/arxiv-2305.14251.md)
- [Long-form factuality in large language models](../sources/arxiv-2403.18802.md)

### [RAG evaluation](../concepts/rag-evaluation.md)

- [Can Large Language Models Resolve Real Java Merge Conflicts? An Evaluation with a Calibrated LLM-as-Judge](../sources/arxiv-2607.27674.md)
- [ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities](../sources/arxiv-2408.04682.md)
- [SWE-PolyBench: A Multi-Language Benchmark for Repository-Level Evaluation of Coding Agents](../sources/arxiv-2504.08703.md)
- [NL2Repo-Bench: Towards Long-Horizon Repository Generation Evaluation of Coding Agents](../sources/arxiv-2512.12730.md)
- [AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](../sources/arxiv-2605.12925.md)
- [RoadmapBench: Evaluating Long-Horizon Agentic Software Development Across Version Upgrades](../sources/arxiv-2605.15846.md)
- [AgentLens: Production-Assessed Trajectory Reviews for Coding Agent Evaluation](../sources/arxiv-2607.06624.md)

### [LLM-as-a-Judge](../concepts/llm-as-judge.md)

- [Can Large Language Models Resolve Real Java Merge Conflicts? An Evaluation with a Calibrated LLM-as-Judge](../sources/arxiv-2607.27674.md)
- [ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities](../sources/arxiv-2408.04682.md)
- [SWE-PolyBench: A Multi-Language Benchmark for Repository-Level Evaluation of Coding Agents](../sources/arxiv-2504.08703.md)
- [NL2Repo-Bench: Towards Long-Horizon Repository Generation Evaluation of Coding Agents](../sources/arxiv-2512.12730.md)
- [AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](../sources/arxiv-2605.12925.md)
- [RoadmapBench: Evaluating Long-Horizon Agentic Software Development Across Version Upgrades](../sources/arxiv-2605.15846.md)
- [AgentLens: Production-Assessed Trajectory Reviews for Coding Agent Evaluation](../sources/arxiv-2607.06624.md)

### [Source-grounded generation](../concepts/grounded-generation.md)

- [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](../sources/arxiv-1908.10084.md)
- [Dense Passage Retrieval for Open-Domain Question Answering](../sources/arxiv-2004.04906.md)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](../sources/arxiv-2005.11401.md)
- [ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction](../sources/arxiv-2112.01488.md)
- [Precise Zero-Shot Dense Retrieval without Relevance Labels](../sources/arxiv-2212.10496.md)
- [Active Retrieval Augmented Generation](../sources/arxiv-2305.06983.md)
- [Retrieval-Augmented Generation for Large Language Models: A Survey](../sources/arxiv-2312.10997.md)

<!-- catalog-discovery:begin -->
## Catalog discovery (awaits review)

Heuristic navigation, not a synthesis or citation claim. See the [complete topic discovery index](../catalog/topic_index.md).

70 catalog entries related to this map:

- [Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach](../sources/arxiv-2612.51150.md) · `catalog_import_only`
- [RLReviewer: Structured Code Review Comment Generation with Verification-Guided Reinforcement Learning](../sources/arxiv-2612.50659.md) · `catalog_import_only`
- [Tell Only What You Know: An Empirical Study of How Coding-Agent Harnesses Report Interrupted Tool Calls](../sources/arxiv-2612.46686.md) · `catalog_import_only`
- [FlashCodeReview: Efficient Agentic Code Review with Breadth-First Reasoning](../sources/arxiv-2612.45092.md) · `catalog_import_only`
- [Scout: Knowledge-Grounded, Telemetry-Gated Multi-Agent Bug Finding for a Production DBMS](../sources/arxiv-2612.40654.md) · `catalog_import_only`
- [DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses](../sources/arxiv-2612.39844.md) · `catalog_import_only`
- [Skill Lock-In: Silent Retirement Failures in Self-Evolving LLM Skill Libraries](../sources/arxiv-2612.38463.md) · `catalog_import_only`
- [Trace Bilevel Skills: Learning Reusable Agent Skills from Execution Traces](../sources/arxiv-2612.38377.md) · `catalog_import_only`
- [One Session or Many? Comparing How LLM Agents Search Code for Specification Violations](../sources/arxiv-2612.37939.md) · `catalog_import_only`
- [Efficient Assertion Judgment Needs More than a Good Detector: A Measurement Audit of Budget-Constrained Agentic Verification](../sources/arxiv-2612.37895.md) · `catalog_import_only`
- [Code Review Comment Smells: Bridging Context-Aware LLM Classification and Practitioner Perspectives](../sources/arxiv-2612.37066.md) · `catalog_import_only`
- [Discovering Recurring Tasks in Language Model Agent Logs by Clustering Execution Traces](../sources/arxiv-2612.36633.md) · `catalog_import_only`
- [When the Story Changes the Review: Measuring Framing Robustness in AI Code Reviewers](../sources/arxiv-2612.36207.md) · `catalog_import_only`
- [Rewriting Their Own Rules: Verifier Signals and Specification Violations in Self-Improving LLM Agents](../sources/arxiv-2612.36177.md) · `catalog_import_only`
- [Prometheon: LLM-Driven Application Generation under Logic-Based Methodological Governance with Verifiable Artifact Chains](../sources/arxiv-2612.35537.md) · `catalog_import_only`
- [Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Them](../sources/arxiv-2612.35337.md) · `catalog_import_only`
- [Testing the Test Oracles of Enterprise Agents: An Execution-Grounded Audit of EnterpriseOps-Gym](../sources/arxiv-2612.35219.md) · `catalog_import_only`
- [What Passing Tests Fail to Reveal About Automated C-to-Rust Translation](../sources/arxiv-2612.35176.md) · `catalog_import_only`
- [When Agent Records Cannot Identify an Origin: Observational Equivalence, Evidence Dependency and Evaluative Reporting in Multi-Agent Incident Forensics](../sources/arxiv-2612.35142.md) · `catalog_import_only`
- [Senior SWE-bench: Evaluating Coding Agents as Senior Software Engineers](../sources/arxiv-2612.35119.md) · `catalog_import_only`
- [RAVEN: Repository-Aware Code Review via Context Navigation and Reusable Review Knowledge](../sources/arxiv-2612.34761.md) · `catalog_import_only`
- [Do LLMs and Coding Agents Know What to Ignore? An Empirical Study of Restricted and Outdated Information](../sources/arxiv-2612.34047.md) · `catalog_import_only`
- [Characterizing Human-Agent Dynamics in Agent-authored Pull Requests](../sources/arxiv-2612.33959.md) · `catalog_import_only`
- [S1Skills: Selecting Agent Skills with LLM-Judge Accuracy at Retrieval Speed](../sources/arxiv-2612.33864.md) · `catalog_import_only`
- [Beyond Verified Code: Residual Proof Admission for Agentic Engineering](../sources/arxiv-2612.33645.md) · `catalog_import_only`
- [The Reliability of Test-Execution Feedback from LLM-Generated Tests in Code Refinement](../sources/arxiv-2612.33596.md) · `catalog_import_only`
- [FrontierAnimation: Benchmarking the Limits of Coding Agents on Complex 2D and 3D Animation Tasks](../sources/arxiv-2612.33372.md) · `catalog_import_only`
- [VeriBRT: Plan-Guided, Evidence-Based Automated Bug Reproduction](../sources/arxiv-2612.33162.md) · `catalog_import_only`
- [When AI Writes the Code: Rethinking the Software Engineering Curriculum](../sources/arxiv-2612.32431.md) · `catalog_import_only`
- [The Road to Merge: Factors and Early Predictors of Acceptance for Agent-Authored Pull Requests](../sources/arxiv-2612.32253.md) · `catalog_import_only`
- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](../sources/arxiv-2612.32088.md) · `catalog_import_only`
- [Do Learned Correctness Evaluators Improve Cross-Generator Code Selection?](../sources/arxiv-2612.31789.md) · `catalog_import_only`
- [Mitigating Non-Determinism in LLM-Based Judges through Ensembling](../sources/arxiv-2612.31630.md) · `catalog_import_only`
- [Canaries in the Harness: Investigating Instruction Compliance in Coding Agents](../sources/arxiv-2612.30697.md) · `catalog_import_only`
- [Same Question, Different Fault: Testing Agent Failure Attribution on Matched Traces](../sources/arxiv-2612.30344.md) · `catalog_import_only`
- [CVDP-Verified: Auditing Verifier Soundness, Automated Harness Repair, and Cross-Family Equivalence Gaps in Hardware LLM Benchmarks](../sources/arxiv-2612.29579.md) · `catalog_import_only`
- ["Fix This, Please": The Price of Delegating Tasks to the GitHub Copilot Cloud Agent](../sources/arxiv-2612.28460.md) · `catalog_import_only`
- [Evaluating Process Rules for AI Coding Agents: A Three-Layer Framework for Compliance, Transfer, and Judge Reliability](../sources/arxiv-2612.27948.md) · `catalog_import_only`
- [Loghub-3.0: A Large-Scale SWE-Aligned Observability Benchmark for Agentic Cloud Systems](../sources/arxiv-2612.27806.md) · `catalog_import_only`
- [SciProgramBench: Can Coding Agents Rebuild Scientific Software from Scratch?](../sources/arxiv-2612.26678.md) · `catalog_import_only`
- [Rechecking Root-Cause Analysis Benchmark Comparisons Without Reruns](../sources/arxiv-2612.26092.md) · `catalog_import_only`
- [ModCue: Model-Based Failure Attribution for LLM-Based Multi-Agent Systems](../sources/arxiv-2612.26013.md) · `catalog_import_only`
- [Claimed Fixed, Merged, but Verified? The Verification Gap in Security Review of Agent-Authored Pull Requests](../sources/arxiv-2612.25697.md) · `catalog_import_only`
- [What does it cost an AI reviewer to find a bug?](../sources/arxiv-2612.25690.md) · `catalog_import_only`
- [Object-Grounded Evidence Access for LLM-Based Microservice Diagnosis](../sources/arxiv-2612.24256.md) · `catalog_import_only`
- [From Open Source to Industry: An Experience Report on Actionability Prediction for Agentic Code Reviews](../sources/arxiv-2612.24188.md) · `catalog_import_only`
- [Harness Matters: Code Execution versus Analytical Tools for Agentic Root Cause Analysis](../sources/arxiv-2612.24182.md) · `catalog_import_only`
- [RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement](../sources/arxiv-2612.22670.md) · `catalog_import_only`
- [A Specification-Driven Framework for AI-Assisted Legacy Software Modernization: Understand, Modernize, Validate](../sources/arxiv-2612.22166.md) · `catalog_import_only`
- [AIRun: A Production Framework for Failure-Driven MCP Tool Evolution](../sources/arxiv-2612.21382.md) · `catalog_import_only`
- [WorkMem: Evolving Workspace Memory for Long-Horizon Agents](../sources/arxiv-2612.20547.md) · `catalog_import_only`
- [Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems](../sources/arxiv-2612.19492.md) · `catalog_import_only`
- [Forth-and-Back: Experiential Learning for Self-Evolving Agents through Back-Propagated Failure Attribution](../sources/arxiv-2612.12383.md) · `catalog_import_only`
- [GoodCodeBench: Evaluating Repository-Level Maintainability Agents from Real Code Reviews](../sources/arxiv-2612.07307.md) · `catalog_import_only`
- [Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations](../sources/arxiv-2612.06202.md) · `catalog_import_only`
- [SKILLTIDE: Managing the Tencent Machine Learning Platform Agent with Evolving Skills](../sources/arxiv-2612.04441.md) · `catalog_import_only`
- [Trace Comparison for Actionable Diagnostics and Improvement of Agentic Systems](../sources/arxiv-2612.04118.md) · `catalog_import_only`
- [Did the Finding Go Away? Evidence for Closing Automated Code Review Findings](../sources/arxiv-2612.02546.md) · `catalog_import_only`
- [MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing](../sources/arxiv-2612.02506.md) · `catalog_import_only`
- [When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents](../sources/arxiv-2612.02313.md) · `catalog_import_only`
- [Does Training-Free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems? An Empirical Study](../sources/arxiv-2612.02273.md) · `catalog_import_only`
- [FineCR: A Fine-Grained Benchmark for Evaluating LLMs on Raising Code Review and its Resolution](../sources/arxiv-2612.01019.md) · `catalog_import_only`
- [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](../sources/arxiv-2612.00862.md) · `catalog_import_only`
- [Context Clash: Prevalence and Limits of Lightweight Detectors for Cross-Tool Coding-Agent Instruction Conflicts](../sources/arxiv-2612.00485.md) · `catalog_import_only`
- [Information Needs in Code Review: What Can an Agent's Trajectory Answer?](../sources/arxiv-2611.40622.md) · `catalog_import_only`
- [What Do Explanations and Fixes Add to LLM Code Review? A Replication on Audited Benchmarks](../sources/arxiv-2611.39209.md) · `catalog_import_only`
- [SWE-Team-Bench: Benchmarking Coding-Agent Teams over Personal Workspaces](../sources/arxiv-2611.38759.md) · `catalog_import_only`
- [Interactive Prompting Assistant: Just-in-Time Requirement Clarification for Agentic Software Development](../sources/arxiv-2611.35585.md) · `catalog_import_only`
- [SkillLens: An Interactive Human-LLM System for Diagnosing and Refining Agent Skills](../sources/arxiv-2611.28706.md) · `catalog_import_only`
- [Why Do Multi-Agent LLM Systems Fail?](../sources/arxiv-2503.13657.md) · `catalog_import_only`
<!-- catalog-discovery:end -->
