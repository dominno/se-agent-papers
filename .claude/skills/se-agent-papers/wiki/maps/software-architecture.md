---
type: concept
title: "Software architecture map"
created: 2026-11-19
tags: ["concept-map"]
---

# Software architecture map

**Status:** This map shows how topics in the corpus relate to one another. Its edges represent conceptual links and carry no claim of experimental causality.

## Concept map

```mermaid
flowchart TD
    C0["Software architecture"]
    C1["Architectural erosion"]
    C2["Repository context"]
    C3["File-system state durability"]
    C4["Benchmark reproducibility"]
    C0 --- C1
    C0 --- C2
    C0 --- C3
    C0 --- C4
```

## Concepts and papers

### [Software architecture](../concepts/architecture-design.md)

- [The OpenHands Software Agent SDK: A Composable and Extensible Foundation for Production Agents](../sources/arxiv-2511.03690.md)
- [Retrieval-Augmented Generation for Large Language Models: A Survey](../sources/arxiv-2312.10997.md)
- [Automated Design of Agentic Systems](../sources/arxiv-2408.08435.md)
- [Multi-agent Architecture Search via Agentic Supernet](../sources/arxiv-2502.04180.md)
- [Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures](../sources/arxiv-2604.03515.md)

### [Architectural erosion](../concepts/architecture-erosion.md)

- [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks](../sources/arxiv-2603.24755.md)
- [SWE-NFI: Studying and Benchmarking Coding Agents for Non-Functional Improvements](../sources/arxiv-2607.27409.md)

### [Repository context](../concepts/repository-context.md)

- [SWE-Adept: An LLM-Based Agentic Framework for Deep Codebase Analysis and Structured Issue Resolution](../sources/arxiv-2603.01327.md)
- [RepoBench: Benchmarking Repository-Level Code Auto-Completion Systems](../sources/arxiv-2306.03091.md)
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](../sources/arxiv-2310.06770.md)
- [SWE-PolyBench: A Multi-Language Benchmark for Repository-Level Evaluation of Coding Agents](../sources/arxiv-2504.08703.md)
- [SetupBench: Assessing Software Engineering Agents' Ability to Bootstrap Development Environments](../sources/arxiv-2507.09063.md)
- [NL2Repo-Bench: Towards Long-Horizon Repository Generation Evaluation of Coding Agents](../sources/arxiv-2512.12730.md)
- [RepoZero: Can LLMs Generate a Code Repository from Scratch?](../sources/arxiv-2605.07122.md)

### [File-system state durability](../concepts/file-system-durability.md)

- [Finding Crash-Consistency Bugs with Bounded Black-Box Crash Testing](../sources/arxiv-1810.02904.md)
- [DurableFS: A File System for Persistent Memory](../sources/arxiv-1811.00757.md)
- [Finding and Analyzing Crash-Consistency Bugs in Persistent-Memory File Systems](../sources/arxiv-2204.06066.md)
- [The Path to Durable Linearizability](../sources/arxiv-2211.07631.md)
- [SquirrelFS: Using the Rust Compiler to Check File-System Crash Consistency](../sources/arxiv-2406.09649.md)
- [Scalable and Accurate Application-Level Crash-Consistency Testing via Representative Testing](../sources/arxiv-2503.01390.md)

### [Benchmark reproducibility](../concepts/comparison-and-reproducibility.md)

- [SWE-Doctor: Guiding Software Engineering Agents with Runtime Diagnosis from Multi-Faceted Bug Reproduction Tests](../sources/arxiv-2607.00990.md)
- [Can Large Language Models Resolve Real Java Merge Conflicts? An Evaluation with a Calibrated LLM-as-Judge](../sources/arxiv-2607.27674.md)
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](../sources/arxiv-2307.13854.md)
- [Identifying the Risks of LM Agents with an LM-Emulated Sandbox](../sources/arxiv-2309.15817.md)
- [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](../sources/arxiv-2403.02691.md)
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](../sources/arxiv-2404.07972.md)
- [$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](../sources/arxiv-2406.12045.md)

<!-- catalog-discovery:begin -->
## Catalog discovery (awaits review)

Heuristic navigation, not a synthesis or citation claim. See the [complete topic discovery index](../catalog/topic_index.md).

113 catalog entries related to this map:

- [SWE-Steer: Evaluating Agent Correction from Error-State Software Engineering Sessions](../sources/arxiv-2612.50907.md) · `catalog_import_only`
- [Midcourse Sentinel: Selective Cancellation and Delivery Control in Agent Workflows](../sources/arxiv-2612.50768.md) · `catalog_import_only`
- [RLReviewer: Structured Code Review Comment Generation with Verification-Guided Reinforcement Learning](../sources/arxiv-2612.50659.md) · `catalog_import_only`
- [AgentBridge: Efficient State Synchronization in Cloud-Edge Agent Systems](../sources/arxiv-2612.50305.md) · `catalog_import_only`
- [WebDevHorizon: Evaluating Coding Agents on Complete Web Feature Delivery](../sources/arxiv-2612.50184.md) · `catalog_import_only`
- [A Framework for Assessing Agentic Software Development Environments](../sources/arxiv-2612.44951.md) · `catalog_import_only`
- [webProgramBench: Can Coding Agents Reconstruct Live Applications from Scratch via Black-Box Interaction?](../sources/arxiv-2612.44359.md) · `catalog_import_only`
- [Team Agents for Multi-User Collaboration: Coordination Mechanisms and Governance](../sources/arxiv-2612.42483.md) · `catalog_import_only`
- [Teaching Coding Agents Engineering Judgment](../sources/arxiv-2612.42393.md) · `catalog_import_only`
- [AutoSE: A Local-First Software Engineering Agent for Small Open-Weight Models](../sources/arxiv-2612.41927.md) · `catalog_import_only`
- [RSIBench: Can AI Agents Improve Their Own Harnesses?](../sources/arxiv-2612.41450.md) · `catalog_import_only`
- [3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements](../sources/arxiv-2612.41291.md) · `catalog_import_only`
- [The Last Line of Code! Reconstituting the Role of Software Engineers in Agentic Coding](../sources/arxiv-2612.41096.md) · `catalog_import_only`
- [Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions](../sources/arxiv-2612.40537.md) · `catalog_import_only`
- [Expecto: Extracting Formal Specifications from Natural Language Description for Trustworthy Oracles](../sources/arxiv-2612.40337.md) · `catalog_import_only`
- [Session Master Kit: Running a Long-Lived Autonomous Loop](../sources/arxiv-2612.39690.md) · `catalog_import_only`
- [Trace Bilevel Skills: Learning Reusable Agent Skills from Execution Traces](../sources/arxiv-2612.38377.md) · `catalog_import_only`
- [Vary the Statement, Not the Attempt: Maximizing Software Engineering Agent Distillation via Statement Portfolios](../sources/arxiv-2612.38031.md) · `catalog_import_only`
- [One Session or Many? Comparing How LLM Agents Search Code for Specification Violations](../sources/arxiv-2612.37939.md) · `catalog_import_only`
- [PurpAgent: Integrating Security Reasoning into Coding Agents](../sources/arxiv-2612.37651.md) · `catalog_import_only`
- [DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent Requirements?](../sources/arxiv-2612.37611.md) · `catalog_import_only`
- [SREORG: Refinement-Aware Program Specification Reorganization](../sources/arxiv-2612.36505.md) · `catalog_import_only`
- [From Design Choices to Engineering Risks: A Large-Scale Empirical Study of Best Practices and Code Smells in Developer-Facing Open-Source Agent Frameworks](../sources/arxiv-2612.36371.md) · `catalog_import_only`
- [Rewriting Their Own Rules: Verifier Signals and Specification Violations in Self-Improving LLM Agents](../sources/arxiv-2612.36177.md) · `catalog_import_only`
- [DEFT: a Metamodel for Agentic Skills](../sources/arxiv-2612.35818.md) · `catalog_import_only`
- [On the Relationship Between Behavioural Instruction Artifacts and Requirements in LLM-Based Systems](../sources/arxiv-2612.35810.md) · `catalog_import_only`
- [Anchor: Automated Generation of Specification and Proof for System Verification](../sources/arxiv-2612.35716.md) · `catalog_import_only`
- [Toward Reproducible Prompt Transfer in Collaborative LLM-Assisted Software Engineering](../sources/arxiv-2612.34681.md) · `catalog_import_only`
- [Beyond Code Generation: Evaluating LLM Agents' Software Engineering Capabilities via Board Game Digitization](../sources/arxiv-2612.34655.md) · `catalog_import_only`
- [Self-Managing Agent Teams Achieve Collective Intelligence](../sources/arxiv-2612.34628.md) · `catalog_import_only`
- [O-Machine: Asynchronous Agent Harnesses for Persistent Intelligence](../sources/arxiv-2612.34304.md) · `catalog_import_only`
- [AERA: Agent-Based Evaluation of Reference Architectures and Blueprints](../sources/arxiv-2612.34289.md) · `catalog_import_only`
- [Do LLMs and Coding Agents Know What to Ignore? An Empirical Study of Restricted and Outdated Information](../sources/arxiv-2612.34047.md) · `catalog_import_only`
- [Same Code, Different Behavior: A Controlled Mutation Study of Code--Documentation Inconsistency in Coding Agents](../sources/arxiv-2612.33345.md) · `catalog_import_only`
- [VeriBRT: Plan-Guided, Evidence-Based Automated Bug Reproduction](../sources/arxiv-2612.33162.md) · `catalog_import_only`
- [Choose Your Moment: Selective Evolution of LLM Agents via Latent Reasoning Dynamics](../sources/arxiv-2612.33056.md) · `catalog_import_only`
- [When AI Writes the Code: Rethinking the Software Engineering Curriculum](../sources/arxiv-2612.32431.md) · `catalog_import_only`
- [Runtime Intervention for Reliable Coding Agents](../sources/arxiv-2612.32257.md) · `catalog_import_only`
- [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](../sources/arxiv-2612.31933.md) · `catalog_import_only`
- [Can Misalignment Spiral out of Control in AI Agent Teams?](../sources/arxiv-2612.31309.md) · `catalog_import_only`
- [Inspectable Control for Structure-Preserving Software Regeneration](../sources/arxiv-2612.30947.md) · `catalog_import_only`
- [Beyond AI for Software Engineering: When Agent Skills Leave the Codebase](../sources/arxiv-2612.30917.md) · `catalog_import_only`
- [SOCR: Applying CPU and Cluster Scheduling Strategies to Recursive Self-Improvement Workflow](../sources/arxiv-2612.30126.md) · `catalog_import_only`
- [Dependencies Discovered During Work: Evidence from Public Jira Histories and a Replay of Declared, Readiness-Aware Development Paths](../sources/arxiv-2612.29455.md) · `catalog_import_only`
- [History-Aware and Scope-Constrained Skill Evolution for Coding Agents](../sources/arxiv-2612.28888.md) · `catalog_import_only`
- [Agent Concurrency Beyond Paging: Lifecycle-Level Memory Management for Fleets of Claude Code Sessions](../sources/arxiv-2612.27996.md) · `catalog_import_only`
- [From Heterogeneous Agents to Production Workflows: Designing and Deploying AGENTBOX](../sources/arxiv-2612.27705.md) · `catalog_import_only`
- [Harness engineering as a capacity substitute for small language models on commodity hardware](../sources/arxiv-2612.27703.md) · `catalog_import_only`
- [Penro Loop: The Endless Ascent Inside a Finite Context Window](../sources/arxiv-2612.27532.md) · `catalog_import_only`
- [Ask2Solve: Teaching Coding Agents to Ask in Multi-Turn Conversations](../sources/arxiv-2612.26814.md) · `catalog_import_only`
- [Ask Me Anything: Towards Designing an Effective Code Chat Agent with Heterogeneous Information Sources](../sources/arxiv-2612.26015.md) · `catalog_import_only`
- [Software Engineering 3.0: A Specification-Driven Agentic Engineering Paradigm](../sources/arxiv-2612.25996.md) · `catalog_import_only`
- [PinPatch: Self-Evolving Agent Procedures that Learn from Failure without Self-Diagnosis](../sources/arxiv-2612.25716.md) · `catalog_import_only`
- [Solving Tasks or Building Spaghetti Repositories? SpaghettiCodeBench: Benchmarking Repository Maintainability Beyond Task Completion](../sources/arxiv-2612.25624.md) · `catalog_import_only`
- [Talking in Code: A Systematic Review of Human-LLM Conversation in Writing and Reviewing Code](../sources/arxiv-2612.25272.md) · `catalog_import_only`
- [BoRSI: Brain-Oriented Recursive Self-Improvement for Agents](../sources/arxiv-2612.24958.md) · `catalog_import_only`
- [Explicit Context-Driven Development: From Vibe Coding to Verifiable Workflows in AI-Augmented Software Engineering](../sources/arxiv-2612.24509.md) · `catalog_import_only`
- [Harness Matters: Code Execution versus Analytical Tools for Agentic Root Cause Analysis](../sources/arxiv-2612.24182.md) · `catalog_import_only`
- [Hinge: Learning Efficient Long-Horizon Software Agents from Compaction Boundaries](../sources/arxiv-2612.23859.md) · `catalog_import_only`
- [SWE-sweep-GUI: Long-Horizon GUI Software Testing for Coding Agents](../sources/arxiv-2612.23840.md) · `catalog_import_only`
- [RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement](../sources/arxiv-2612.23623.md) · `catalog_import_only`
- [Same Issues, Different Fixes: Code Quality in LLM-Generated and Human-Written Patches](../sources/arxiv-2612.23351.md) · `catalog_import_only`
- [SHIGURE: Connecting Software Architecture Analysis and Evolution in One Geometry](../sources/arxiv-2612.22869.md) · `catalog_import_only`
- [RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement](../sources/arxiv-2612.22670.md) · `catalog_import_only`
- [The Hidden Domain Model: A Generative Benchmark for Domain Model Reconstruction from Incomplete Requirements](../sources/arxiv-2612.22397.md) · `catalog_import_only`
- [Endless-Harness: Parallel Context Management and On-Demand Skill Routing for Long-Horizon Agents](../sources/arxiv-2612.22220.md) · `catalog_import_only`
- [A Specification-Driven Framework for AI-Assisted Legacy Software Modernization: Understand, Modernize, Validate](../sources/arxiv-2612.22166.md) · `catalog_import_only`
- [Structure-Aware Uncertainty in LLM Code Generation: From Error Prediction to Agentic Routing](../sources/arxiv-2612.22031.md) · `catalog_import_only`
- [SWE-Quant: Benchmarking Coding Agents on Real-World Quantitative Finance Tasks](../sources/arxiv-2612.21946.md) · `catalog_import_only`
- [RSI-Drift: Do Recursively Self-Improving Agents Evolve in the Right Direction When the World Changes?](../sources/arxiv-2612.21771.md) · `catalog_import_only`
- [From Tasks to Projects: Long-Horizon Software Engineering Agents](../sources/arxiv-2612.21569.md) · `catalog_import_only`
- [AIRun: A Production Framework for Failure-Driven MCP Tool Evolution](../sources/arxiv-2612.21382.md) · `catalog_import_only`
- [How Much Should the AI Write? Lessons from Rewriting TeX in Rust](../sources/arxiv-2612.21108.md) · `catalog_import_only`
- [WorkMem: Evolving Workspace Memory for Long-Horizon Agents](../sources/arxiv-2612.20547.md) · `catalog_import_only`
- [Structured Comp-UT: Regression-Aware Compositional Unit Tests and Execution-Gated Verification for Repository-Level Software Engineering](../sources/arxiv-2612.20535.md) · `catalog_import_only`
- [Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems](../sources/arxiv-2612.19492.md) · `catalog_import_only`
- [ReachabilityBench: Diagnosing LLMs on Controlled Method-Reachability Tasks](../sources/arxiv-2612.18450.md) · `catalog_import_only`
- [Beyond Performance: Evaluating LLM Explanations and Errors in CrowdRE Requirement Classification](../sources/arxiv-2612.18255.md) · `catalog_import_only`
- [GenByCode: Can Coding Agents Do the Job of Image Generation Models?](../sources/arxiv-2612.18142.md) · `catalog_import_only`
- [Localized Uncertainty in LLM-Generated Code: Hidden-State Signals for Hallucination Detection](../sources/arxiv-2612.17685.md) · `catalog_import_only`
- [How AI Agents Refactor, and How We Perceive It](../sources/arxiv-2612.17282.md) · `catalog_import_only`
- [Does One Question Suffice? Single-Turn Clarification for Underspecified Code Generation](../sources/arxiv-2612.17115.md) · `catalog_import_only`
- [UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding](../sources/arxiv-2612.16094.md) · `catalog_import_only`
- [Rethinking Mutation Testing When the Natural Language Specification Is the Program](../sources/arxiv-2612.16085.md) · `catalog_import_only`
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../sources/arxiv-2612.15607.md) · `catalog_import_only`
- [CATCH: Counterfactual Assessment of Trajectory Context Handling for Long-Horizon Agents](../sources/arxiv-2612.15367.md) · `catalog_import_only`
- [Measuring the Mistakes: Evaluating Code Hallucinations in LLMs](../sources/arxiv-2612.12651.md) · `catalog_import_only`
- [From LLM Reasoning to Verified Behavior: Execution-Grounded Specification Induction for Compatibility Auditing](../sources/arxiv-2612.12648.md) · `catalog_import_only`
- [Coding Agents (Don't) Adhere to Process Requirements](../sources/arxiv-2612.12229.md) · `catalog_import_only`
- [Trustworthiness of Coding Agents: A Software Development Lifecycle-Oriented Survey](../sources/arxiv-2612.11858.md) · `catalog_import_only`
- [Short Branching: Revealing Early Resolvability in Software Engineering Agents](../sources/arxiv-2612.08921.md) · `catalog_import_only`
- [GoodCodeBench: Evaluating Repository-Level Maintainability Agents from Real Code Reviews](../sources/arxiv-2612.07307.md) · `catalog_import_only`
- [Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It](../sources/arxiv-2612.04613.md) · `catalog_import_only`
- [SKILLTIDE: Managing the Tencent Machine Learning Platform Agent with Evolving Skills](../sources/arxiv-2612.04441.md) · `catalog_import_only`
- [Locally Correct, Globally Wrong: The Defects Humans Had to Catch in an Agent-Built System](../sources/arxiv-2612.04234.md) · `catalog_import_only`
- [Toward Information-Aware and Verifiable Agentic Systems for Software Engineering](../sources/arxiv-2612.03971.md) · `catalog_import_only`
- [ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents](../sources/arxiv-2612.03336.md) · `catalog_import_only`
- [Does Training-Free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems? An Empirical Study](../sources/arxiv-2612.02273.md) · `catalog_import_only`
- [Tracing Decisions to Value: Measuring What People Contribute When Agents Build Software](../sources/arxiv-2612.01940.md) · `catalog_import_only`
- [Evaluating Code Slop in Long-Horizon Coding Agents](../sources/arxiv-2612.01914.md) · `catalog_import_only`
- [ReleaseSynth: Scaling Data from Software Evolution for Long-Horizon Coding Agents](../sources/arxiv-2612.01824.md) · `catalog_import_only`
- [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](../sources/arxiv-2612.00862.md) · `catalog_import_only`
- [SWE-GPU-Bench: Can Language Models Solve Real-World GPU Software Engineering Tasks?](../sources/arxiv-2611.41278.md) · `catalog_import_only`
- [Early Adoption, Use, and Maintenance of the Agent Package Manager in Open-Source Software](../sources/arxiv-2611.40659.md) · `catalog_import_only`
- [BTAE: Bottom-Up Traceable Agentic Engineering via Deterministic Knowledge Graphs and Four-Dimensional Epistemic Governance](../sources/arxiv-2611.40640.md) · `catalog_import_only`
- [What Do Explanations and Fixes Add to LLM Code Review? A Replication on Audited Benchmarks](../sources/arxiv-2611.39209.md) · `catalog_import_only`
- [Interactive Prompting Assistant: Just-in-Time Requirement Clarification for Agentic Software Development](../sources/arxiv-2611.35585.md) · `catalog_import_only`
- [SWE-sweep: Can Agents Autonomously Find and Fix Bugs?](../sources/arxiv-2611.35250.md) · `catalog_import_only`
- [Software-Engineering-as-an-Artifact: From Engines to Systems That Build Themselves](../sources/arxiv-2611.30247.md) · `catalog_import_only`
- [RepoLaunch: Automating Build and Management of Code Repositories across Languages and Platforms](../sources/arxiv-2603.05026.md) · `catalog_import_only`
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](../sources/arxiv-2507.09089.md) · `catalog_import_only`
- [SWE-smith: Scaling Data for Software Engineering Agents](../sources/arxiv-2504.21798.md) · `catalog_import_only`
- [SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?](../sources/arxiv-2410.03859.md) · `catalog_import_only`
<!-- catalog-discovery:end -->
