# Digital Mind Map System Design

Date: 2026-03-12
Target: expert_teacher_ai_app_version_2

This document defines a high-precision design for the learner mind map system. It specifies how the system represents the "digital brain map," how it knows the learner's current state, how data is stored, and which algorithms convert evidence into actionable learning guidance. The design is grounded in the existing app model but pushes it toward a more rigorous, self-optimizing cognition engine.

## Goals Mapped to Capabilities

The design explicitly addresses the goals you listed, each mapped to a measurable capability:

- Do not repeat what the learner already knows: Explanation targeting + stable anchor detection + repetition suppression.
- Free mind and coherent samayama: Conceptual alignment + contradiction resolution + stable anchor progression.
- Know what is left to teach: Knowledge boundary detection + learning path generation.
- Can the person solve the given problem: Problem-solving frontier estimation.
- Most coherent version combining all data: Universal conceptual alignment + canonical graph matching.
- Recombine knowledge into new ideas: Recombination potential + insight opportunity detection.
- Precision of understanding: Operational knowledge verification + depth scoring.
- Explanation targeting: Anchor-driven explanations + adaptive analogy selection.
- Self-optimizing cognitive system: Active learning loop with expected information gain.
- Skill readiness evaluation: Prereq completeness + frustration risk forecast.
- Learning path generation: Weighted shortest path in prerequisite graph.
- Hire person and create teams: Cognitive signatures + complementarity matching.
- Cognitive diversity measurement: Profile vector similarity and complementarity.
- Insight opportunity detection: Cross-domain bridge gaps and synthesis prompts.
- Condensed representation: Fingerprint string + signature vector.
- Forgetting prediction: Spaced repetition risk model.

## Representation Strategy (Best Way to Represent Information)

Foundational memory is not the collection of data sources. Data sources are raw signals. Foundational memory is the structured and organized state that the algorithms run on.

The core representation is layered so that raw signals are separated from operational memory and derived summaries:

1. Data Sources (not foundational)
   - Conversation turns, probes, write-mode artifacts, external assessments, and documents.
   - These are inputs, not the memory core.

2. Foundational Memory Core (structured operational state)
   - Canonical concept registry (concept keys, labels, synonyms, definitions).
   - Concept state (confidence, depth, evidence strength, last seen, decay parameters).
   - Relation state (typed edges, prerequisites, contradictions, strengths).
   - Problem-class capability (domain, depth, difficulty, accuracy).
   - Stability state (forgetting risk, next review, reinforcement).
   - Explanation anchors (stable anchors, do-not-repeat list).
   - Misconceptions and confusion signals (explicitly tracked).
   - Skill readiness state (blockers, readiness, frustration risk).

3. Mind Map Snapshot (derived intelligence)
   - Cached metrics: boundary, frontier, alignment, recombination, precision, readiness.
   - Used in UI and AI prompt steering.

4. Cognitive Signature (condensed vector)
   - A short vector summarizing the learner's cognitive structure.
   - Used for team formation, diversity measurement, and similarity matching.

This layered design is the best representation because it keeps raw signals separate from the operational memory, and keeps operational memory separate from derived summaries. It allows the system to revise its understanding without losing the underlying evidence.

## Foundational Memory Core (Structured Memory That Algorithms Run On)

This is the organized memory. It is computed from raw signals but becomes the canonical state used by every algorithm. It must be explicit and continuously updated.

Minimal core schema (conceptual):

- concepts: { conceptKey, label, confidence, depth, evidenceStrength, lastSeenAt, decayLambda }
- relations: { from, to, type, strength, contradiction, prerequisite }
- microConceptFacets: { conceptKey, facetId, facetType, confidence, depth, lastSeenAt }
- problemClasses: { classId, requiredFacets, depth, difficulty, successProb, discrimination }
- frontier: { domain, depth, difficultyTheta, accuracyByDepth }
- stability: { forgettingRisk, nextReviewAt, reinforcementHistory }
- anchors: { stableAnchors, avoidRepeats }
- misconceptions: { conceptKey, correction, confidence }
- readiness: { readinessScore, blockers, frustrationRisk }
- alignment: { coherenceScore, contradictions, misconceptionCount }
- recombination: { crossDomainEdges, bridgeNodes, associativePower }
- path: { missingPrereqs, prioritizedSteps }

Micro-concept facets are mandatory. A concept like positional encoding is stored as facets with independent confidence, depth, and evidence, so the system can distinguish which positional-encoding problems are solvable and which are not.

Example facets for positional encoding:

- purpose (why order is needed)
- construction (sinusoidal vs learned)
- boundary conditions (extrapolation, relative vs absolute)
- failure modes (aliasing, scaling)
- transfer links (effects on attention)

Problem-class capability sits above facets: each class references the required facets and tracks the learner's success probability by depth and difficulty.

How the core enables your goals:

- Do not repeat: anchors + high-confidence concept state prevent re-teaching.
- Coherent samayama: alignment and contradictions drive coherence repair.
- Knowledge boundary detection: confidence bands plus probe instability mark edges.
- Problem-solving frontier: frontier state tracks the hardest solvable problems.
- Universal alignment: canonical registry plus contradiction resolution aligns to truth.
- Recombination: bridge nodes and cross-domain relations reveal synthesis.
- Precision of understanding: depth + evidenceStrength separate vague from operational.
- Explanation targeting: anchors connect new ideas to stable knowledge.
- Self-optimization: frontier and probe outcomes select next highest gain.
- Skill readiness: readiness and blockers predict frustration risk.
- Learning path: prerequisite relations + missing concepts form shortest path.
- Teams and hiring: signature vectors and complementarity measures.
- Cognitive diversity: similarity and domain non-overlap metrics.
- Insight detection: missing cross-domain edges suggest synthesis points.
- Condensed representation: signature vector + fingerprint string.
- Forgetting prediction: stability and decay parameters drive review queues.

## Curated Q-Matrix Question Bank (Central System)

The curated question bank lives in the central system, not in the learner profile. This keeps difficulty and discrimination calibrated across all learners and prevents drift or leakage. The learner profile stores only attempt history and inferred capability.

Every question is tagged with a Q-matrix entry that maps it to the micro-concept facets and problem classes it tests. Each entry should include:

- questionId and problemClassId
- requiredFacets (micro-concepts)
- depth (surface, mechanism, boundary, transfer)
- difficulty and discrimination (IRT parameters)
- novelty tag and anti-duplication cluster

This ensures we can learn more from fewer questions and avoid asking many similar items.

## Capability-Gated Retrieval (Information Gain)

Questions are retrieved when the learner is likely to be in the most informative band, not when they are guaranteed to succeed. Selection rules:

- target predicted success in a mid-band (for example 40-70 percent)
- maximize expected information gain over the learner's frontier and boundary
- enforce diversity constraints to avoid near-duplicate probes
- increase difficulty only when prerequisite facets are stable

This drives boundary expansion with minimal question count.

## Breakthrough vs Application Scoring

Breakthrough potential is not the same as application skill. The system must keep separate scores for:

- transfer to novel problem classes
- recombination across domains
- causal explanation quality
- originality and mechanism-first reasoning

Two learners with similar concept confidence can diverge sharply on these scores, so they will not be ranked the same.

## System Data Flow

1. Ingest learner input and probes (raw signals).
2. Canonicalize into concept keys and relation candidates.
3. Update the Foundational Memory Core (concept state, relation state, frontier, forgetting).
4. Generate mind map snapshot metrics from the Foundational Memory Core.
5. Use the snapshot to drive explanations, probes, and learning path selection.

## Algorithms (Core Intelligence)

### 1) Concept Extraction and Canonicalization

Algorithm: Hybrid semantic normalization.

- Use a canonical concept dictionary.
- Map surface text to canonical concept keys using synonym rules and embedding similarity.
- If no match is found, create a new concept key and store it in the dictionary.

Outcome: A single concept never becomes multiple nodes due to phrasing.

### 2) Evidence Scoring and Confidence Update

Algorithm: Bayesian knowledge tracing with evidence weights.

Each concept has mastery probability p.

Update rule:

- p' = sigmoid( logit(p) + w_source + w_depth + w_consistency - w_decay )

Where:

- w_source depends on evidence type (probe > explanation > user recall).
- w_depth increases for mechanism or transfer-level success.
- w_consistency penalizes contradictions.
- w_decay grows with time since last retrieval.

This gives confidence that is probabilistic, explainable, and time-aware.

### 3) Forgetting Prediction

Algorithm: Spaced repetition decay model.

- retention = exp(-lambda * days_since_last_recall)
- risk = (1 - retention) * (1 - confidence)

Items with high risk enter the review queue. This directly enables the reinforcement loop.

### 4) Knowledge Boundary Detection

Algorithm: Boundary band detection.

- Boundary concepts are those with confidence in a mid-low band and unstable probe outcomes.
- Confusion signals are misconceptions or contradiction edges.

Boundary score:

- boundary_score = 1 - (num_boundary + 0.5 * num_confusions) / total_concepts

This yields an explicit "edge of knowledge" map.

### 5) Problem-Solving Frontier

Algorithm: Depth-difficulty frontier (IRT + depth threshold).

- Each probe is tagged with depth and difficulty.
- The learner's ability theta is estimated using a 2PL IRT model.
- Frontier = highest difficulty where P(correct) >= 0.6 and sample_count >= 2, prioritized by depth level.

This directly answers what problems they can solve right now.

### 6) Conceptual Alignment (Coherence)

Algorithm: Contradiction resolution + canonical alignment.

Inputs:

- Contradict edges in the graph.
- Misconception nodes.
- Canonical concept graph references.

Coherence score:

- coherence = 1 - (0.6 * misconception_rate + 0.4 * contradiction_rate)

Alignment score:

- alignment = 0.7 * coherence + 0.3 * observation_precision

The system moves the learner toward a coherent, contradiction-free map.

### 7) Recombination Potential

Algorithm: Bridge centrality + cross-domain edges.

- Cross-domain edges represent knowledge transfer.
- Associative Power Score (APS) reflects a node's connectivity.

Recombination:

- recombination_score = 0.6 * (cross_domain_edges / total_edges) + 0.4 * avg_APS

Nodes with high APS become bridge concepts for insight generation.

### 8) Precision of Understanding

Algorithm: Operational knowledge detection.

Operational knowledge means:

- Mechanism or transfer probes are passed.
- The concept has repeated evidence across sessions.

Precision score:

- precision = 0.7 * (operational_concepts / total_concepts) + 0.3 * observation_precision

This ensures vague familiarity is separated from real operational knowledge.

### 9) Explanation Targeting (Do Not Repeat)

Algorithm: Anchor-based explanation steering.

- Stable anchors are high-confidence concepts with strong evidence and high centrality.
- Avoid repeats by tracking recent explanations and mastered anchors.

The system forces explanations to build from anchors, not re-teach them.

### 10) Skill Readiness

Algorithm: Prereq completeness + frustration risk.

- Prereq completeness uses the prerequisite graph.
- Frustration risk is estimated from probe failure streaks and response time spikes.

Readiness:

- readiness = 0.6 * overall_health + 0.4 * (1 - fragile_ratio)

If readiness is below threshold, the system pauses skill acquisition and strengthens prerequisites.

### 11) Learning Path Generation

Algorithm: Weighted shortest path in prerequisite graph.

- Target capability is mapped to a set of prerequisite concepts.
- Missing or fragile concepts are weighted higher.
- The shortest weighted path yields the minimum concept set to master next.

This is the shortest path from current knowledge to desired capability.

### 12) Insight Opportunity Detection

Algorithm: Cross-domain synthesis search.

- Select high-confidence nodes in different domains.
- If no edge exists between them, propose a synthesis.

This identifies new understanding opportunities with minimal new input.

### 13) Cognitive Diversity and Team Formation

Algorithm: Cognitive signature vector + cosine similarity.

Each learner is represented by:

- [overall_health, observation_precision, frontier_depth, recombination, alignment, error_type, top_domains]

Similarity = cosine_similarity(signatureA, signatureB)

Complementarity = 1 - similarity + domain_non_overlap

Teams are formed by maximizing complementarity while maintaining a minimum coherence overlap.

## Storage and Representation in the App

Current storage uses a profile JSON file persisted via the Vite local sync endpoint. The following fields are already present and correspond to parts of the Foundational Memory Core:

- graph: concept and relation state (core operational memory)
- masteryIndex: concept confidence and stability state (core operational memory)
- dykSessions: probe history (evidence used to update the core)
- sessions: raw conversation evidence (inputs)
- mindMap: cached snapshot (derived view)

The curated Q-matrix question bank is centralized on the server. The learner profile stores only question attempt history and inferred capability, not the full bank.

Recommended additions to make the Foundational Memory Core explicit and complete:

- foundationalMemory: a single object that owns the operational state
  - concepts: { conceptKey, label, confidence, depth, evidenceStrength, lastSeenAt, decayLambda }
  - relations: { from, to, type, strength, contradiction, prerequisite }
  - microConceptFacets: { conceptKey, facetId, facetType, confidence, depth, lastSeenAt }
  - problemClasses: { classId, requiredFacets, depth, difficulty, successProb }
  - problemFrontier: { domain, depth, difficulty, accuracyByDepth }
  - stability: { forgettingRisk, nextReviewAt, reinforcementHistory }
  - anchors: { stableAnchors, avoidRepeats }
  - misconceptions: { conceptKey, correction, confidence }
  - skillReadiness: { readinessScore, blockers, frustrationRisk }
  - questionAttempts: { questionId, classId, result, responseTimeMs, noveltyTag }

This makes it unambiguous that the algorithms run on the structured core, not on raw data sources.

## How the System Knows the Learner's State

The system never guesses from a single message. It aggregates evidence across time:

- What is known is represented by high-confidence concepts with stable probe success.
- What is not known is represented by low confidence, boundary concepts, and failed probes.
- What is confused is represented by misconceptions and contradiction edges.
- What is fragile is represented by high forgetting risk and low reinforcement.

All of this is computed from the Foundational Memory Core, then summarized into a mind map snapshot to guide the next teaching action.

## Implementation Notes (Aligned to Current Code)

The current code already maintains parts of the Foundational Memory Core through graph and masteryIndex, and computeMindMapSnapshot derives a snapshot. This design extends it by:

- Making the Foundational Memory Core explicit as a first-class structure.
- Adding an evidence ledger for full traceability (inputs, not the core).
- Introducing IRT-based difficulty estimation for the problem-solving frontier.
- Using active learning with expected information gain for probe selection.
- Expanding canonical alignment with a global concept ontology.
- Integrating the central Q-matrix question bank with capability-gated retrieval.

## Implementation-Ready Plan (What Code to Write)

This section is written for direct implementation. It spells out the exact modules, schemas, and logic to build, and it highlights alternatives that must be compared.

### A) Schema Extensions (Foundational Memory Core)

Add a first-class foundationalMemory object to the learner profile:

```ts
foundationalMemory: {
  concepts: Array<{
    conceptKey: string;
    label: string;
    confidence: number;
    depth: 'surface' | 'mechanism' | 'boundary' | 'transfer';
    evidenceStrength: number;
    lastSeenAt: number;
    decayLambda: number;
  }>;
  microConceptFacets: Array<{
    conceptKey: string;
    facetId: string;
    facetType: 'purpose' | 'construction' | 'boundary' | 'failure' | 'transfer' | 'definition' | 'other';
    confidence: number;
    depth: 'surface' | 'mechanism' | 'boundary' | 'transfer';
    lastSeenAt: number;
  }>;
  relations: Array<{
    from: string;
    to: string;
    type: 'requires' | 'causes' | 'enables' | 'contradicts' | 'refines' | 'part_of';
    strength: number;
    contradiction?: boolean;
    prerequisite?: boolean;
  }>;
  problemClasses: Array<{
    classId: string;
    requiredFacets: string[];
    depth: 'surface' | 'mechanism' | 'boundary' | 'transfer';
    difficulty: number;
    successProb: number;
    discrimination?: number;
  }>;
  frontier: {
    domain: string;
    depth: 'surface' | 'mechanism' | 'boundary' | 'transfer' | 'none';
    difficultyTheta: number;
    accuracyByDepth: Record<'surface' | 'mechanism' | 'boundary' | 'transfer', number>;
  };
  stability: Array<{
    conceptKey: string;
    forgettingRisk: number;
    nextReviewAt: number;
    reinforcementHistory: number[];
  }>;
  anchors: {
    stableAnchors: string[];
    avoidRepeats: string[];
  };
  misconceptions: Array<{
    conceptKey: string;
    correction: string;
    confidence: number;
  }>;
  readiness: {
    readinessScore: number;
    blockers: string[];
    frustrationRisk: number;
  };
  questionAttempts: Array<{
    questionId: string;
    classId: string;
    result: 'correct' | 'incorrect' | 'partial';
    responseTimeMs: number;
    noveltyTag?: string;
    timestamp: number;
  }>;
}
```

### B) Central Q-Matrix Bank (Server)

Create a server-side store that is not copied into the learner profile:

```ts
QuestionBankItem = {
  questionId: string;
  text: string;
  problemClassId: string;
  requiredFacets: string[];
  depth: 'surface' | 'mechanism' | 'boundary' | 'transfer';
  difficulty: number;
  discrimination: number;
  noveltyTag: string;
  antiDupCluster: string;
}
```

### C) Core Update Pipeline (Services)

Build a deterministic pipeline that runs on every new evidence event:

1. Canonicalize text to concept keys and facet candidates.
2. Update concept confidence and facet confidence using the evidence model.
3. Update relations and contradiction flags.
4. Update problem-class successProb using question attempts.
5. Update forgetting risk and nextReviewAt.
6. Regenerate anchors and avoidRepeats lists.
7. Refresh frontier metrics and mind map snapshot.

### D) Evidence Update Rules (Concrete Math)

Use Bayesian update with decay:

- new_logit = logit(old_conf) + w_source + w_depth - w_decay - w_contradiction
- confidence = sigmoid(new_logit)

Define w_source by evidence type:

- explicit correct solution: +0.9
- partial solution: +0.4
- correct explanation: +0.6
- incorrect: -0.9
- contradiction: -0.6

Define w_depth by depth:

- surface: +0.1
- mechanism: +0.3
- boundary: +0.5
- transfer: +0.7

### E) Capability-Gated Question Retrieval

Selection logic:

1. Compute predicted success probability for each candidate question.
2. Filter to target band (for example 0.4 to 0.7).
3. Maximize expected information gain on boundary and frontier.
4. Enforce novelty and anti-duplication clusters.
5. If no candidates, relax band outward gradually.

### F) Breakthrough vs Application Scoring

Maintain separate scores:

- applicationScore: weighted accuracy on known problem classes
- transferScore: accuracy on novel classes with low similarity
- recombinationScore: success on cross-domain items
- causalScore: performance on mechanism and boundary questions

Expose these in cognitive signature to prevent identical ratings for different learners.

### G) UI and Prompt Integration

Add panels that show:

- boundary facets
- frontier depth and difficulty
- recommended next probe
- transfer vs application split

Prompt steering must use:

- stableAnchors to avoid repetition
- boundary facets to target explanations
- frontier depth to set challenge level

### H) Minimal File Changes (App)

1. types/core.ts: add foundationalMemory types.
2. utils/helpers.ts: add update pipeline functions and retrieval selection.
3. services/storage.ts: persist foundationalMemory.
4. services/ai.ts: inject anchor and boundary directives.
5. components/KnowledgeMapScreen.tsx: add facet and frontier panels.

## Alternatives to Compare (Choose and Lock)

These alternatives must be judged before final implementation:

1. Concept-first vs question-first modeling
   - Concept-first is easier to teach from.
   - Question-first yields stronger capability signals.

2. IRT vs simpler percent-correct
   - IRT gives stronger discrimination but requires more data.
   - Percent-correct is easier but weaker at frontier detection.

3. Centralized question bank vs per-learner bank
   - Centralized preserves calibration and fairness.
   - Per-learner allows personalization but drifts quickly.

4. LLM extraction vs manual tagging
   - LLM is scalable but noisy.
   - Manual tagging is precise but expensive.

5. Real-time updates vs batch updates
   - Real-time supports immediate adaptation.
   - Batch reduces cost and noise.

The default recommendation is: concept-first, IRT, centralized bank, LLM extraction with human review, and real-time updates for key fields.

## Decision Log (Lock Choices as We Go)

Use this to avoid drift and to keep the architecture consistent.

- Decision: Modeling approach (concept-first vs question-first)
  - Status: Pending
  - Default: Concept-first with question evidence layered in
  - Rationale: Teaching requires concept structure, questions give capability signal

- Decision: Frontier estimation (IRT vs percent-correct)
  - Status: Pending
  - Default: IRT with fallback to percent-correct for low data
  - Rationale: Stronger discrimination, safer under uncertainty

- Decision: Question bank (central vs per-learner)
  - Status: Pending
  - Default: Centralized bank, per-learner attempt history only
  - Rationale: Calibration consistency, hiring-grade validity

- Decision: Extraction quality (LLM vs manual)
  - Status: Pending
  - Default: LLM extraction with human review for gold sets
  - Rationale: Scale with periodic precision checks

- Decision: Update cadence (real-time vs batch)
  - Status: Pending
  - Default: Real-time for core confidence, nightly for derived analytics
  - Rationale: Immediate adaptivity with stable summaries

## Phased Implementation Plan (What to Build Next)

Each phase is designed to be shippable, testable, and reversible.

Phase 0: Validation Harness

- Add a synthetic learner generator with known ground-truth knowledge.
- Add a probe simulator to test boundary and frontier logic.
- Success: predicted frontier and boundary match simulated truth within tolerance.

Phase 1: Foundational Memory Core Schema

- Add foundationalMemory types and migrations.
- Persist core into profile JSON and load with defaults.
- Success: new profiles persist without breaking existing UI.

Phase 2: Q-Matrix Bank Service (Server)

- Implement a server store for the curated question bank.
- Add retrieval endpoint with filters (depth, novelty, class).
- Success: deterministic question retrieval given a capability state.

Phase 3: Evidence Update Pipeline

- Implement canonicalization + facet extraction.
- Implement confidence update rules and forgetting model.
- Update problem-class success probabilities from attempts.
- Success: a single attempt updates facets, frontier, and anchors.

Phase 4: Capability-Gated Question Selection

- Implement information-gain selection with diversity constraints.
- Gate by prerequisite stability before increasing difficulty.
- Success: selection targets the 40-70 percent band and avoids duplicates.

Phase 5: UI and Prompt Integration

- Add boundary facet panels and frontier metrics to KnowledgeMapScreen.
- Inject stable anchors and boundary facets into prompt steering.
- Success: AI no longer repeats stable anchors and probes boundary facets.

Phase 6: Evaluation and Benchmarking

- Create a benchmark set of learners and Q-matrix outcomes.
- Measure prediction accuracy for transfer and breakthrough scores.
- Success: high correlation between predicted and actual performance.

## Best Path Forward (Lock-First Checklist)

We should not start large implementation until the following are clarified and locked. This is the minimal set of decisions to make the system second to none.

1. Define problem classes and facets for one seed domain (for example transformers).
2. Build a small but gold-standard Q-matrix bank (30 to 50 items).
3. Validate that facet confidence and frontier predictions match actual performance.
4. Lock the evidence update rules and decay model with concrete parameters.
5. Establish evaluation metrics and acceptance thresholds.

Once these are done, Phase 1 to Phase 3 can begin safely.

## Open Questions (Must Answer Before Full Build)

1. What is the official taxonomy of micro-concept facets per domain?
2. How will difficulty and discrimination be estimated for new questions?
3. What is the acceptable error rate for boundary detection?
4. How will contradictions be resolved when evidence conflicts?
5. What is the minimum data needed to assert a problem class is mastered?

## Metrics and Acceptance Criteria

We must evaluate the system using explicit metrics that map to the goals:

- Boundary precision: percent of boundary concepts that are truly unstable.
- Frontier accuracy: match between predicted frontier and test-set performance.
- Transfer validity: correlation between transferScore and novel problem success.
- Repetition avoidance: percent of responses that re-teach stable anchors.
- Learning efficiency: knowledge gain per probe.

Initial acceptance thresholds:

- Boundary precision >= 0.75
- Frontier accuracy >= 0.70
- Repetition avoidance >= 0.90
- Learning efficiency improvement >= 20 percent over baseline

## Risk Register (Prevent Failure Modes)

- Risk: LLM extraction noise inflates false confidence.
  - Mitigation: gold-set audits + confidence decay penalties.
- Risk: Q-matrix drift over time.
  - Mitigation: centralized calibration and periodic re-estimation of IRT.
- Risk: Overfitting to question bank.
  - Mitigation: holdout bank + transfer validation.
- Risk: Misuse for hiring without fairness checks.
  - Mitigation: bias testing, explainability, opt-in usage.

## Minimal Research Needed Before Final Lock

If we want the strongest system, we should run a short research sprint:

- Validate IRT vs percent-correct on a small dataset.
- Validate facet taxonomy coverage for one domain.
- Measure information gain of capability-gated selection.
- Determine evidence weight calibration for correct vs partial vs incorrect.

## Summary: What We Must Do

1. Build the gold-standard Q-matrix seed set.
2. Implement foundationalMemory schema and update pipeline.
3. Integrate capability-gated question selection.
4. Validate against the benchmark and refine weights.

## Calibration Protocol (Difficulty and Discrimination)

We must formalize how difficulty and discrimination are estimated for each question.

Phase 1 (pilot):

- Start with expert-initialized difficulty and discrimination.
- Collect pilot responses (at least 50 attempts per question).
- Fit a 2PL IRT model to estimate difficulty (b) and discrimination (a).

Phase 2 (ongoing):

- Re-estimate parameters after each new 200 attempts or on version release.
- Freeze parameters per bank version for consistency.

Fallback:

- If data is sparse, use percent-correct with Bayesian smoothing.

## Contradiction Resolution Policy

When evidence conflicts, we must define explicit behavior:

1. If contradiction is between two facets of the same concept:
   - Mark concept as unstable and lower confidence.
   - Route a boundary probe to resolve.
2. If contradiction is between two concepts:
   - Add a contradiction relation edge.
   - Decrease confidence in the weaker evidence source.
3. If repeated contradictions persist:
   - Split concept into two variants or mark as misconception.

## Extraction Reliability Guardrails

LLM extraction must be validated before updating memory:

- If extraction confidence < 0.6, do not update memory, request clarification or probe.
- If confidence is between 0.6 and 0.8, update with low weight.
- If confidence > 0.8, apply standard weight.

Store extraction confidence alongside each evidence event.

## Evaluation Threshold Tuning

Before full build, run synthetic learner simulations:

- Adjust acceptance thresholds until they are achievable but strict.
- Lock thresholds per domain for comparability.

## Seed Domain Plan (Transformers as the First Gold Set)

We will start with a single domain so that calibration is precise. The first domain will be Transformers.

### Facet Taxonomy (Transformers)

Each concept has facets. These are the minimal facets we must encode:

1. Positional Encoding
   - purpose (why order matters)
   - construction (sinusoidal vs learned)
   - boundary (sequence length extrapolation)
   - failure (aliasing or scaling issues)
   - transfer (impact on attention patterns)

2. Self-Attention
   - purpose (contextual weighting)
   - mechanism (QK^T, softmax, V aggregation)
   - boundary (quadratic complexity, long sequence limits)
   - failure (attention collapse, head redundancy)
   - transfer (multi-head diversity)

3. Multi-Head Attention
   - purpose (parallel subspaces)
   - mechanism (head projections, concat, output projection)
   - boundary (head count vs dimension tradeoff)
   - failure (redundant heads)
   - transfer (specialized heads and interpretability)

4. Layer Normalization
   - purpose (stabilization)
   - mechanism (normalize per token)
   - boundary (training stability vs batch norm)
   - failure (incorrect axis)
   - transfer (post-norm vs pre-norm)

5. Residual Connections
   - purpose (gradient flow)
   - mechanism (skip addition)
   - boundary (depth scaling)
   - failure (over-reliance on residual path)
   - transfer (deep transformer stability)

6. Feed-Forward Blocks
   - purpose (nonlinear transformation)
   - mechanism (two linear layers with activation)
   - boundary (width vs capacity)
   - failure (under-parameterization)
   - transfer (gated FFN variants)

### Q-Matrix Seed Set (30-50 Items)

For each concept, define questions across depths:

- surface: definition or identification
- mechanism: derive or explain the computation
- boundary: explain limits or failure modes
- transfer: apply to a novel or cross-domain scenario

Each question must map to:

- one primary facet
- one depth level
- one problem class

### Example Problem Classes (Transformers)

- Class PE-1: compute sinusoidal encoding values
- Class PE-2: reason about generalization beyond training length
- Class ATT-1: derive attention output for a toy input
- Class MHA-1: compute multi-head output shape and parameters
- Class LN-1: explain why layer norm works for variable batch size

### Evidence Labels for the Seed Set

For each question attempt, record:

- correctness (correct, partial, incorrect)
- response time (proxy for fluency)
- explanation quality (mechanism-level if present)

### Success Criteria for Seed Domain

- boundary precision >= 0.75 on transformer concepts
- frontier accuracy >= 0.70 within transformer problem classes
- repetition avoidance >= 0.90 within transformer teaching

### Seed Q-Matrix Draft (Transformers, 30 Items)

Each question below includes the minimum metadata needed for initial calibration. Difficulty and discrimination are initial estimates and must be re-estimated after pilot data.

| questionId | problemClassId | facetType | depth | difficulty | discrimination | noveltyTag | antiDupCluster | question |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q-PE-01 | PE-1 | construction | mechanism | 0.30 | 0.90 | calc | PE-calc | Compute the sinusoidal positional encoding value for position 2, dimension 4 with d_model = 8. |
| Q-PE-02 | PE-2 | boundary | boundary | 0.55 | 1.10 | explain | PE-boundary | Why do sinusoidal encodings generalize better to longer sequences than learned absolute embeddings? |
| Q-PE-03 | PE-3 | transfer | transfer | 0.70 | 1.20 | design | PE-transfer | Choose absolute or relative positional encoding for 64k context and justify. |
| Q-PE-04 | PE-4 | failure | boundary | 0.60 | 1.00 | edgecase | PE-failure | A model fails on sequences longer than training. Explain how learned positional embeddings cause this. |
| Q-PE-05 | PE-5 | purpose | mechanism | 0.40 | 0.90 | explain | PE-purpose | Explain how positional encoding changes the attention dot-product in a single head. |
| Q-ATT-01 | ATT-1 | mechanism | mechanism | 0.35 | 1.00 | calc | ATT-calc | Given small Q, K, V matrices, compute one attention output vector. |
| Q-ATT-02 | ATT-2 | purpose | mechanism | 0.40 | 0.90 | explain | ATT-purpose | Why is the dot-product scaled by sqrt(d_k) before softmax? |
| Q-ATT-03 | ATT-3 | boundary | boundary | 0.50 | 1.10 | explain | ATT-boundary | Describe why self-attention has quadratic time with sequence length. |
| Q-ATT-04 | ATT-4 | failure | boundary | 0.65 | 1.20 | edgecase | ATT-failure | What happens when attention logits are extremely large before softmax? |
| Q-ATT-05 | ATT-5 | transfer | transfer | 0.75 | 1.30 | transfer | ATT-transfer | How would you apply attention to a graph with variable node counts? |
| Q-MHA-01 | MHA-1 | construction | mechanism | 0.35 | 0.95 | calc | MHA-calc | Compute parameter count for multi-head attention with d_model=512 and 8 heads. |
| Q-MHA-02 | MHA-2 | mechanism | mechanism | 0.40 | 1.00 | explain | MHA-mech | Explain the concat and output projection step in multi-head attention. |
| Q-MHA-03 | MHA-3 | boundary | boundary | 0.55 | 1.10 | explain | MHA-boundary | What is the tradeoff if number of heads is too large for fixed d_model? |
| Q-MHA-04 | MHA-4 | failure | boundary | 0.65 | 1.20 | edgecase | MHA-failure | How can you detect redundant heads in a trained model? |
| Q-MHA-05 | MHA-5 | transfer | transfer | 0.70 | 1.25 | transfer | MHA-transfer | Give an example where head specialization improves interpretability. |
| Q-LN-01 | LN-1 | construction | mechanism | 0.30 | 0.90 | calc | LN-calc | Compute layer norm for a token vector with mean and variance given. |
| Q-LN-02 | LN-2 | purpose | mechanism | 0.40 | 0.95 | explain | LN-purpose | Why does layer norm work with variable batch sizes while batch norm does not? |
| Q-LN-03 | LN-3 | boundary | boundary | 0.60 | 1.10 | explain | LN-boundary | Compare pre-norm and post-norm transformers and stability implications. |
| Q-LN-04 | LN-4 | failure | boundary | 0.55 | 1.05 | edgecase | LN-failure | What breaks if you normalize across the batch dimension instead of features? |
| Q-LN-05 | LN-5 | transfer | transfer | 0.65 | 1.15 | transfer | LN-transfer | How would you adapt layer norm to an RNN cell? |
| Q-RES-01 | RES-1 | construction | mechanism | 0.35 | 0.95 | calc | RES-calc | Given an input and sublayer output, compute the residual block output. |
| Q-RES-02 | RES-2 | purpose | mechanism | 0.40 | 1.00 | explain | RES-purpose | Explain how residual connections improve gradient flow. |
| Q-RES-03 | RES-3 | boundary | boundary | 0.55 | 1.10 | explain | RES-boundary | Why do very deep transformers sometimes require residual scaling? |
| Q-RES-04 | RES-4 | failure | boundary | 0.60 | 1.15 | edgecase | RES-failure | What happens if the residual path dominates the learned path? |
| Q-RES-05 | RES-5 | transfer | transfer | 0.70 | 1.20 | transfer | RES-transfer | Provide an example of residual use outside transformers and the motivation. |
| Q-FFN-01 | FFN-1 | construction | mechanism | 0.35 | 0.95 | calc | FFN-calc | Compute parameter count for a transformer FFN with d_model=512 and d_ff=2048. |
| Q-FFN-02 | FFN-2 | purpose | mechanism | 0.40 | 0.95 | explain | FFN-purpose | Why is a nonlinearity needed in the feed-forward block? |
| Q-FFN-03 | FFN-3 | boundary | boundary | 0.55 | 1.05 | explain | FFN-boundary | What is the tradeoff between FFN width and model capacity? |
| Q-FFN-04 | FFN-4 | failure | boundary | 0.60 | 1.15 | edgecase | FFN-failure | Describe symptoms of an under-parameterized FFN block. |
| Q-FFN-05 | FFN-5 | transfer | transfer | 0.70 | 1.20 | transfer | FFN-transfer | Explain how a gated linear unit variant changes the FFN behavior. |

### Answer Check Templates (for Automated Scoring)

Each question should have a minimal answer check template. The goal is not perfect grading, but reliable signal extraction for the foundational memory core.

Format:

```
AnswerCheck = {
  questionId: string;
  requiredConcepts: string[];
  requiredFacets: string[];
  keySteps: string[];
  minimalCorrect: string[];
  commonErrors: string[];
}
```

Example templates:

```
Q-PE-01:
requiredConcepts: ["positional_encoding", "sinusoidal_encoding"]
requiredFacets: ["construction"]
keySteps: ["use sin/cos with frequency based on dim index", "apply position index"]
minimalCorrect: ["uses sin for even dims and cos for odd dims", "computes value for pos=2"]
commonErrors: ["uses learned embedding", "omits frequency scaling"]

Q-ATT-01:
requiredConcepts: ["self_attention", "softmax"]
requiredFacets: ["mechanism"]
keySteps: ["compute QK^T", "scale by sqrt(d_k)", "softmax", "multiply by V"]
minimalCorrect: ["full pipeline with numeric output"]
commonErrors: ["skips scaling", "softmax on wrong axis"]
```

### Answer Check Coverage Plan (All Seed Questions)

For every seed question, create a compact AnswerCheck entry with:

- numeric tolerance (for calculations)
- required steps (ordered list)
- minimal correct signals (keywords or formulas)
- critical errors (must mark incorrect)

Scoring rule:

- correct if all required steps are present and no critical errors.
- partial if >= 60 percent of required steps are present and no critical errors.

This is the minimum viable rubric needed to drive reliable updates in the foundational memory core.

## Canonical Concept Keys and Facet IDs (Seed Domains)

We must lock these identifiers before coding. They are used across the Q-matrix, foundational memory, and answer checks.

Transformers:

- positional_encoding: facets
  - pe.purpose
  - pe.construction
  - pe.boundary
  - pe.failure
  - pe.transfer
- self_attention: facets
  - att.purpose
  - att.mechanism
  - att.boundary
  - att.failure
  - att.transfer
- multi_head_attention: facets
  - mha.purpose
  - mha.mechanism
  - mha.boundary
  - mha.failure
  - mha.transfer
- layer_norm: facets
  - ln.purpose
  - ln.mechanism
  - ln.boundary
  - ln.failure
  - ln.transfer
- residual_connections: facets
  - res.purpose
  - res.mechanism
  - res.boundary
  - res.failure
  - res.transfer
- feed_forward: facets
  - ffn.purpose
  - ffn.mechanism
  - ffn.boundary
  - ffn.failure
  - ffn.transfer

Optimization:

- gradient_descent: facets
  - gd.purpose
  - gd.mechanism
  - gd.boundary
  - gd.failure
  - gd.transfer
- loss_functions: facets
  - loss.purpose
  - loss.mechanism
  - loss.boundary
  - loss.failure
  - loss.transfer
- regularization: facets
  - reg.purpose
  - reg.mechanism
  - reg.boundary
  - reg.failure
  - reg.transfer

## Question Bank Versioning and Drift Control

- Each question bank release is versioned (for example v1.0, v1.1).
- Learner attempts store the bank version.
- Difficulty and discrimination are re-estimated per version.
- Deprecated questions remain for longitudinal comparison but are not served.

This prevents calibration drift and keeps hiring-grade validity intact.

## Simulation Harness (Minimal Spec)

We need a quick simulation tool to validate the update rules before real data.

Inputs:

- synthetic learner profiles with true mastery per facet
- a question bank slice with known facet mapping

Outputs:

- predicted mastery per facet after N attempts
- boundary and frontier accuracy
- repetition avoidance rate

Pass criteria:

- facet mastery error <= 0.15 on average
- frontier accuracy >= 0.70
- repetition avoidance >= 0.90

## Answer Checks (Seed Bank, Full Coverage)

Below are compact AnswerCheck entries for the seed questions. Each entry is intentionally minimal but sufficient to drive the evidence update rules.

Format reminder:

```
questionId:
  requiredConcepts: [...]
  requiredFacets: [...]
  keySteps: [...]
  minimalCorrect: [...]
  commonErrors: [...]
```

Transformers:

Q-PE-01:
  requiredConcepts: ["positional_encoding", "sinusoidal_encoding"]
  requiredFacets: ["pe.construction"]
  keySteps: ["compute angle = pos / 10000^(2i/d_model)", "use sin for even, cos for odd", "plug pos=2"]
  minimalCorrect: ["mentions sin/cos split", "uses scaling term", "numeric or symbolic output"]
  commonErrors: ["uses learned embeddings", "drops scaling term"]

Q-PE-02:
  requiredConcepts: ["positional_encoding"]
  requiredFacets: ["pe.boundary"]
  keySteps: ["fixed function", "generalizes to unseen positions"]
  minimalCorrect: ["sinusoidal is deterministic for any length", "learned embeddings are limited to trained indices"]
  commonErrors: ["claims learned embeddings generalize better"]

Q-PE-03:
  requiredConcepts: ["positional_encoding", "relative_position"]
  requiredFacets: ["pe.transfer"]
  keySteps: ["identify long-context requirement", "argue relative or rotary encoding"]
  minimalCorrect: ["prefers relative/rotary for long context", "justifies with extrapolation"]
  commonErrors: ["chooses learned absolute without justification"]

Q-PE-04:
  requiredConcepts: ["positional_encoding"]
  requiredFacets: ["pe.failure"]
  keySteps: ["learned embeddings finite", "unseen indices fail"]
  minimalCorrect: ["learned embedding table has no entries beyond training length"]
  commonErrors: ["claims attention itself fails without positional info"]

Q-PE-05:
  requiredConcepts: ["self_attention", "positional_encoding"]
  requiredFacets: ["pe.purpose"]
  keySteps: ["positional vectors alter Q/K", "changes dot-products"]
  minimalCorrect: ["adds position info to embeddings", "affects attention scores"]
  commonErrors: ["says it changes V only"]

Q-ATT-01:
  requiredConcepts: ["self_attention"]
  requiredFacets: ["att.mechanism"]
  keySteps: ["QK^T", "scale", "softmax", "multiply by V"]
  minimalCorrect: ["full pipeline with correct order"]
  commonErrors: ["skips scaling", "softmax on wrong axis"]

Q-ATT-02:
  requiredConcepts: ["self_attention"]
  requiredFacets: ["att.purpose"]
  keySteps: ["scale to control variance", "stabilize softmax"]
  minimalCorrect: ["prevents large dot-products causing sharp softmax"]
  commonErrors: ["claims scale increases signal"]

Q-ATT-03:
  requiredConcepts: ["self_attention"]
  requiredFacets: ["att.boundary"]
  keySteps: ["pairwise token interactions"]
  minimalCorrect: ["complexity O(n^2) due to all-pairs attention"]
  commonErrors: ["claims O(n)"]

Q-ATT-04:
  requiredConcepts: ["softmax"]
  requiredFacets: ["att.failure"]
  keySteps: ["softmax saturation", "near one-hot"]
  minimalCorrect: ["leads to peaky attention and vanishing gradients"]
  commonErrors: ["claims softmax becomes uniform"]

Q-ATT-05:
  requiredConcepts: ["self_attention"]
  requiredFacets: ["att.transfer"]
  keySteps: ["nodes as tokens", "attention over neighbors or all nodes"]
  minimalCorrect: ["maps nodes to Q/K/V and computes attention"]
  commonErrors: ["describes convolution only"]

Q-MHA-01:
  requiredConcepts: ["multi_head_attention"]
  requiredFacets: ["mha.mechanism"]
  keySteps: ["count W_q W_k W_v W_o", "dimensions per head"]
  minimalCorrect: ["parameter count formula or numeric total"]
  commonErrors: ["counts per head without concat"]

Q-MHA-02:
  requiredConcepts: ["multi_head_attention"]
  requiredFacets: ["mha.mechanism"]
  keySteps: ["concat head outputs", "apply output projection"]
  minimalCorrect: ["explains concat then linear projection"]
  commonErrors: ["claims averaging heads"]

Q-MHA-03:
  requiredConcepts: ["multi_head_attention"]
  requiredFacets: ["mha.boundary"]
  keySteps: ["head dimension shrinks", "capacity tradeoff"]
  minimalCorrect: ["too many heads reduces per-head dimension"]
  commonErrors: ["claims more heads always better"]

Q-MHA-04:
  requiredConcepts: ["multi_head_attention"]
  requiredFacets: ["mha.failure"]
  keySteps: ["measure head similarity", "attention patterns overlap"]
  minimalCorrect: ["use cosine similarity or correlation of heads"]
  commonErrors: ["claims redundancy is impossible"]

Q-MHA-05:
  requiredConcepts: ["multi_head_attention"]
  requiredFacets: ["mha.transfer"]
  keySteps: ["example of head specialization"]
  minimalCorrect: ["heads attend to syntax vs semantics or positions"]
  commonErrors: ["no example"]

Q-LN-01:
  requiredConcepts: ["layer_norm"]
  requiredFacets: ["ln.mechanism"]
  keySteps: ["compute mean/variance", "normalize", "apply gamma/beta"]
  minimalCorrect: ["correct formula"]
  commonErrors: ["normalizes across batch"]

Q-LN-02:
  requiredConcepts: ["layer_norm", "batch_norm"]
  requiredFacets: ["ln.purpose"]
  keySteps: ["layer norm uses features only", "batch norm uses batch stats"]
  minimalCorrect: ["works with batch size 1"]
  commonErrors: ["claims batch norm is independent of batch size"]

Q-LN-03:
  requiredConcepts: ["layer_norm"]
  requiredFacets: ["ln.boundary"]
  keySteps: ["pre-norm more stable", "post-norm harder for deep stacks"]
  minimalCorrect: ["pre-norm improves gradient flow"]
  commonErrors: ["claims no difference"]

Q-LN-04:
  requiredConcepts: ["layer_norm"]
  requiredFacets: ["ln.failure"]
  keySteps: ["wrong axis mixes batch info", "leaks statistics"]
  minimalCorrect: ["destroys per-token normalization"]
  commonErrors: ["claims it just rescales"]

Q-LN-05:
  requiredConcepts: ["layer_norm"]
  requiredFacets: ["ln.transfer"]
  keySteps: ["apply within time step"]
  minimalCorrect: ["normalize hidden state per time step"]
  commonErrors: ["use batch norm in sequence"]

Q-RES-01:
  requiredConcepts: ["residual_connections"]
  requiredFacets: ["res.mechanism"]
  keySteps: ["add input to sublayer output"]
  minimalCorrect: ["output = x + f(x)"]
  commonErrors: ["concatenate instead of add"]

Q-RES-02:
  requiredConcepts: ["residual_connections"]
  requiredFacets: ["res.purpose"]
  keySteps: ["improves gradient flow", "avoids vanishing"]
  minimalCorrect: ["skip connection allows identity mapping"]
  commonErrors: ["claims it reduces parameters"]

Q-RES-03:
  requiredConcepts: ["residual_connections"]
  requiredFacets: ["res.boundary"]
  keySteps: ["scaling residual for stability"]
  minimalCorrect: ["prevents activation explosion"]
  commonErrors: ["says scaling is unrelated"]

Q-RES-04:
  requiredConcepts: ["residual_connections"]
  requiredFacets: ["res.failure"]
  keySteps: ["model ignores learned path"]
  minimalCorrect: ["learned sublayer contributes near zero"]
  commonErrors: ["claims residual prevents learning"]

Q-RES-05:
  requiredConcepts: ["residual_connections"]
  requiredFacets: ["res.transfer"]
  keySteps: ["example outside transformers"]
  minimalCorrect: ["ResNet blocks for CNNs"]
  commonErrors: ["no example"]

Q-FFN-01:
  requiredConcepts: ["feed_forward"]
  requiredFacets: ["ffn.mechanism"]
  keySteps: ["count two linear layers", "weights and biases"]
  minimalCorrect: ["parameter count formula or numeric total"]
  commonErrors: ["counts one layer only"]

Q-FFN-02:
  requiredConcepts: ["feed_forward"]
  requiredFacets: ["ffn.purpose"]
  keySteps: ["introduce nonlinearity", "increase expressivity"]
  minimalCorrect: ["nonlinearity enables complex functions"]
  commonErrors: ["claims nonlinearity reduces capacity"]

Q-FFN-03:
  requiredConcepts: ["feed_forward"]
  requiredFacets: ["ffn.boundary"]
  keySteps: ["width vs capacity tradeoff"]
  minimalCorrect: ["larger d_ff increases capacity but cost"]
  commonErrors: ["says no tradeoff"]

Q-FFN-04:
  requiredConcepts: ["feed_forward"]
  requiredFacets: ["ffn.failure"]
  keySteps: ["underfitting symptoms"]
  minimalCorrect: ["low training accuracy or high bias"]
  commonErrors: ["confuses with overfitting"]

Q-FFN-05:
  requiredConcepts: ["feed_forward"]
  requiredFacets: ["ffn.transfer"]
  keySteps: ["gated linear unit explanation"]
  minimalCorrect: ["gate controls information flow"]
  commonErrors: ["says GLU is just dropout"]

Optimization:

Q-GD-01:
  requiredConcepts: ["gradient_descent"]
  requiredFacets: ["gd.mechanism"]
  keySteps: ["w_new = w - lr * grad"]
  minimalCorrect: ["applies update rule correctly"]
  commonErrors: ["adds gradient"]

Q-GD-02:
  requiredConcepts: ["gradient_descent"]
  requiredFacets: ["gd.boundary"]
  keySteps: ["step too large", "divergence"]
  minimalCorrect: ["overshoots and diverges"]
  commonErrors: ["claims convergence faster always"]

Q-GD-03:
  requiredConcepts: ["gradient_descent", "momentum"]
  requiredFacets: ["gd.transfer"]
  keySteps: ["smooths oscillations", "accelerates along shallow direction"]
  minimalCorrect: ["reduces zig-zag in ravines"]
  commonErrors: ["says momentum only increases lr"]

Q-GD-04:
  requiredConcepts: ["gradient_descent"]
  requiredFacets: ["gd.failure"]
  keySteps: ["oscillate around minimum", "diverge"]
  minimalCorrect: ["describes oscillation/divergence"]
  commonErrors: ["says no effect"]

Q-GD-05:
  requiredConcepts: ["gradient_descent"]
  requiredFacets: ["gd.purpose"]
  keySteps: ["negative gradient points steepest descent"]
  minimalCorrect: ["gradient is direction of greatest increase"]
  commonErrors: ["confuses sign"]

Q-Loss-01:
  requiredConcepts: ["loss_functions"]
  requiredFacets: ["loss.purpose"]
  keySteps: ["cross-entropy matches classification likelihood"]
  minimalCorrect: ["better gradients for classification"]
  commonErrors: ["claims MSE equivalent"]

Q-Loss-02:
  requiredConcepts: ["loss_functions"]
  requiredFacets: ["loss.boundary"]
  keySteps: ["local minima, no guarantee of global optimum"]
  minimalCorrect: ["non-convex means multiple local minima"]
  commonErrors: ["claims global optimum always found"]

Q-Loss-03:
  requiredConcepts: ["loss_functions"]
  requiredFacets: ["loss.mechanism"]
  keySteps: ["derive d/dw of (y - wx)^2"]
  minimalCorrect: ["gradient formula with -2x(y-wx)"]
  commonErrors: ["sign error"]

Q-Loss-04:
  requiredConcepts: ["loss_functions"]
  requiredFacets: ["loss.failure"]
  keySteps: ["sigmoid saturation", "small gradients"]
  minimalCorrect: ["near 0 or 1 gradient vanishes"]
  commonErrors: ["says gradients explode"]

Q-Loss-05:
  requiredConcepts: ["loss_functions"]
  requiredFacets: ["loss.transfer"]
  keySteps: ["Huber/MAE robust to outliers"]
  minimalCorrect: ["chooses Huber or MAE with justification"]
  commonErrors: ["chooses MSE for outliers"]

Q-Reg-01:
  requiredConcepts: ["regularization"]
  requiredFacets: ["reg.mechanism"]
  keySteps: ["adds lambda * w to gradient"]
  minimalCorrect: ["gradient includes weight decay term"]
  commonErrors: ["adds to loss but not gradient"]

Q-Reg-02:
  requiredConcepts: ["regularization"]
  requiredFacets: ["reg.failure"]
  keySteps: ["high bias, poor training fit"]
  minimalCorrect: ["underfitting symptoms"]
  commonErrors: ["confuses with overfitting"]

Q-Reg-03:
  requiredConcepts: ["regularization"]
  requiredFacets: ["reg.boundary"]
  keySteps: ["L1 induces sparsity", "L2 smooth shrinkage"]
  minimalCorrect: ["compares sparsity vs stability"]
  commonErrors: ["claims they are identical"]

Q-Reg-04:
  requiredConcepts: ["regularization"]
  requiredFacets: ["reg.transfer"]
  keySteps: ["dropout for co-adaptation", "weight decay for smoothness"]
  minimalCorrect: ["both reduce overfitting differently"]
  commonErrors: ["claims they are redundant"]

Q-Reg-05:
  requiredConcepts: ["regularization"]
  requiredFacets: ["reg.purpose"]
  keySteps: ["reduce variance", "trade bias for generalization"]
  minimalCorrect: ["ties regularization to bias-variance tradeoff"]
  commonErrors: ["says it only increases training accuracy"]

### Second Seed Domain (Optimization Basics)

Add a second seed domain to validate that the system generalizes beyond transformers. Use a smaller initial bank (15 items) to start.

Core concepts and facets:

1. Gradient Descent
   - purpose, mechanism, boundary (learning rate), failure (divergence), transfer (momentum)
2. Loss Functions
   - purpose, mechanism, boundary (non-convex), failure (vanishing gradients), transfer (robust losses)
3. Regularization
   - purpose, mechanism, boundary (over-regularization), failure (underfitting), transfer (dropout vs weight decay)

### Seed Questions (Optimization, 15 Items)

| questionId | problemClassId | facetType | depth | difficulty | discrimination | noveltyTag | antiDupCluster | question |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q-GD-01 | GD-1 | mechanism | mechanism | 0.30 | 0.90 | calc | GD-calc | Compute one gradient descent update step for w given grad and learning rate. |
| Q-GD-02 | GD-2 | boundary | boundary | 0.50 | 1.05 | explain | GD-boundary | What happens if the learning rate is too large? |
| Q-GD-03 | GD-3 | transfer | transfer | 0.65 | 1.15 | transfer | GD-transfer | Why does momentum help in ravine-shaped loss landscapes? |
| Q-GD-04 | GD-4 | failure | boundary | 0.55 | 1.10 | edgecase | GD-failure | Describe oscillation or divergence caused by an overly large learning rate. |
| Q-GD-05 | GD-5 | purpose | mechanism | 0.35 | 0.95 | explain | GD-purpose | Why does following the negative gradient locally reduce loss? |
| Q-Loss-01 | LS-1 | purpose | mechanism | 0.35 | 0.90 | explain | LS-purpose | Why is cross-entropy preferred over MSE for classification? |
| Q-Loss-02 | LS-2 | boundary | boundary | 0.55 | 1.10 | explain | LS-boundary | What does non-convexity imply for global optimization guarantees? |
| Q-Loss-03 | LS-3 | mechanism | mechanism | 0.40 | 1.00 | calc | LS-calc | Compute the gradient of MSE loss with respect to a linear model weight. |
| Q-Loss-04 | LS-4 | failure | boundary | 0.60 | 1.15 | edgecase | LS-failure | Explain vanishing gradients for saturated sigmoid in classification. |
| Q-Loss-05 | LS-5 | transfer | transfer | 0.65 | 1.20 | transfer | LS-transfer | Choose a robust loss for outliers and justify (for example Huber). |
| Q-Reg-01 | REG-1 | mechanism | mechanism | 0.35 | 0.95 | explain | REG-mech | How does L2 regularization change the gradient update? |
| Q-Reg-02 | REG-2 | failure | boundary | 0.55 | 1.10 | edgecase | REG-failure | Describe underfitting symptoms caused by over-regularization. |
| Q-Reg-03 | REG-3 | boundary | boundary | 0.55 | 1.10 | explain | REG-boundary | Compare L1 and L2 regularization in terms of sparsity and stability. |
| Q-Reg-04 | REG-4 | transfer | transfer | 0.65 | 1.20 | transfer | REG-transfer | Compare dropout and weight decay for transformers and why both are used. |
| Q-Reg-05 | REG-5 | purpose | mechanism | 0.35 | 0.90 | explain | REG-purpose | Explain regularization as a bias-variance tradeoff control. |

## Deep Alternatives Analysis (Choose the Best Path)

This section compares stronger alternatives and explains why the chosen path is best for a world-class system.

### 1) Memory Architecture

Option A: Concept-first with facet + question evidence (chosen)
Pros:
- Supports teaching directly (concept map).
- Supports hiring and capability (question evidence).
- Scales across domains.
Cons:
- Requires more schema complexity.

Option B: Question-first only
Pros:
- High signal for capability and hiring.
Cons:
- Poor for explanation targeting and curriculum sequencing.

Option C: Document-first embeddings only
Pros:
- Fast to build.
Cons:
- Weak boundary detection, weak reasoning about transfer.

Decision: Option A is best for both teaching and evaluation.

### 2) Frontier Estimation

Option A: IRT-based frontier (chosen)
Pros:
- Calibrates difficulty across learners.
- Estimates discrimination.
Cons:
- Requires more data.

Option B: Percent-correct bands
Pros:
- Simpler, works with small data.
Cons:
- Unstable for hiring decisions.

Decision: Use IRT with fallback to percent-correct when data is sparse.

### 3) Question Selection Strategy

Option A: Expected information gain (chosen)
Pros:
- Maximizes signal per question.
Cons:
- Requires prediction model.

Option B: Curriculum progression
Pros:
- Simpler, stable.
Cons:
- Slower boundary discovery.

Decision: Use information gain with curriculum guardrails.

### 4) Canonical Concept Alignment

Option A: Curated global ontology + LLM mapping (chosen)
Pros:
- High coherence and interpretability.
Cons:
- Requires ontology maintenance.

Option B: Unsupervised concept clustering
Pros:
- Lower upfront effort.
Cons:
- Weak alignment and explainability.

Decision: Curated ontology with scalable LLM mapping is best for coherence.

### 5) Breakthrough Detection

Option A: Transfer + recombination scoring (chosen)
Pros:
- Captures novel synthesis.
Cons:
- Requires cross-domain tagging.

Option B: Simple correctness on hard items
Pros:
- Simple to compute.
Cons:
- Confounds memorization with insight.

Decision: Use transfer + recombination scoring for true breakthrough detection.

## High-Confidence Milestone (Ready-to-Build Checklist)

We should only move into full implementation when all items are true:

1. Seed domains defined with facet taxonomy and at least 30 Q-matrix items each.
2. Evidence update rules validated on a simulated learner set.
3. Frontier prediction stable (variance below target on repeated runs).
4. Repetition avoidance tested with stable anchors.
5. Transfer and breakthrough scores correlate with novel task performance.

When these pass, we are at a high-confidence milestone and should proceed to full build.

## What Makes This Non-Average

- It is event-sourced and explainable.
- It separates raw evidence from derived metrics.
- It uses principled models from cognitive science and psychometrics.
- It supports team formation and organizational cognition.
- It continuously optimizes its own teaching strategy with measurable gains.

This design turns memory into a dynamic cognitive engine, not a static history.
