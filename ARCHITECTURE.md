# ARCHITECTURE.md

# NeuroRoute
### Behavior-Driven Multimodal Notification Routing System

---

## 1. Vision

NeuroRoute is a deterministic-first AI system for personalized WhatsApp notification routing.

**Principle:** Deterministic modules compute behavioral intelligence, safety signals, context and evidence. The LLM performs reasoning only.

---

## 2. Design Principles

1. Deterministic preprocessing
2. Behavior-driven personalization
3. Safety before reasoning
4. Retrieval before generation
5. Structured reasoning via Decision Cards
6. Modular implementation
7. Explainable outputs
8. Architecture is frozen during implementation

---

## 3. High-Level Pipeline

```text
Incoming Message
        │
        ▼
Multimodal Processing
(Text / OCR / Voice)
        │
        ▼
Context Retrieval
        │
        ▼
Adaptive Behavioral Intelligence Engine (ABIE)
        │
        ▼
Safety Engine
        │
        ▼
Evidence Retrieval
        │
        ▼
Decision Card Builder
        │
        ▼
LLM Router
        │
        ▼
output.csv
```

---

# 4. Repository Structure

```text
neuroroute/
│
├── main.py
├── config.py
├── requirements.txt
├── models/
├── data/
├── multimodal/
├── behavior/
├── safety/
├── retrieval/
├── llm/
├── output/
└── utils/
```

---

# 5. Core Data Models (Module Contracts)

Every module exchanges **typed objects** instead of raw dictionaries.

## RepositoryData

```python
RepositoryData
├── messages
├── users
├── groups
├── group_members
├── businesses
├── user_business_history
├── message_history
├── message_events
├── images
├── voice_notes
└── notification_summary
```

---

## MediaSummary

```python
MediaSummary
├── media_type
├── summary
├── transcript
├── contains_qr
├── extracted_text
└── metadata
```

---

## ContextBundle

```python
ContextBundle
├── user
├── group
├── business
├── history
├── events
└── notification_summary
```

---

## BehaviorProfile

```python
BehaviorProfile
├── family_priority
├── promotion_affinity
├── business_trust
├── voice_preference
├── image_engagement
├── group_importance
├── trust_score
└── notification_fatigue
```

---

## BehaviorState

```python
BehaviorState
├── state
├── confidence
└── state_scores
```

Possible states:

- Focused
- Family Active
- Shopping Active
- Notification Fatigue
- Highly Engaged
- Quiet Mode
- Neutral

---

## RiskAssessment

```python
RiskAssessment
├── risk_score
├── scam_score
├── spam_score
├── media_risk
├── business_trust
└── forward_risk
```

---

## Evidence

```python
Evidence
├── message_ids
├── similarity_scores
└── retrieval_reason
```

---

## DecisionCard

```python
DecisionCard
├── message_summary
├── media_summary
├── context
├── behavior_profile
├── behavior_state
├── risk
├── evidence
└── metadata
```

The LLM only receives the **DecisionCard**.

---

# 6. Module Responsibilities

## Data Loader

Input: dataset/

Output: RepositoryData

Responsibilities:
- Load CSVs
- Validate schema
- Type conversion
- Build indexes

---

## Multimodal Processing

Input:
- Message
- Media

Output:
MediaSummary

Responsibilities:
- OCR
- Voice transcription
- Image summarization
- QR detection

---

## Context Retrieval

Input:
- Message
- RepositoryData

Output:
ContextBundle

Responsibilities:
- User lookup
- Group lookup
- Business lookup
- History retrieval
- Notification summary retrieval

---

## Adaptive Behavioral Intelligence Engine (ABIE)

Input:
- ContextBundle

Outputs:
- BehaviorProfile
- BehaviorState

Responsibilities:
- Long-term behavioral modeling
- Current behavioral state estimation
- Deterministic feature computation

---

## Safety Engine

Input:
- Message
- MediaSummary
- ContextBundle

Output:
RiskAssessment

Responsibilities:
- Scam detection
- Spam detection
- Forward risk
- Business trust
- Media risk

---

## Evidence Retrieval

Input:
- ContextBundle

Output:
Evidence

Responsibilities:
- Similar message retrieval
- Same sender/business/group retrieval
- Historical evidence selection

---

## Decision Card Builder

Input:
BehaviorProfile
BehaviorState
RiskAssessment
MediaSummary
ContextBundle
Evidence

Output:
DecisionCard

---

## LLM Router

Input:
DecisionCard

Output:
- action
- message_type
- reason

Rules:
- Never compute behavior
- Never compute trust
- Never compute risk
- Only reason over structured inputs

---

## Output Writer

Produces:

message_id,action,message_type,reason,confidence,evidence_message_ids

---

# 7. Deterministic Metrics

Family Priority =
0.40×ReplyRate +
0.30×OpenRate +
0.20×(1-DismissRate) +
0.10×MentionResponseRate

Promotion Affinity =
PromotionOpens / PromotionReceived

Business Trust =
0.30×Verified +
0.25×SuccessfulOrders +
0.20×HistoricalOpens +
0.15×PaymentHistory -
0.10×Reports

Notification Fatigue =
Normalize(
Notifications +
Dismissals +
Ignored -
Opened)

Trust Score =
0.45×Relationship +
0.30×HistoricalReliability +
0.25×Verification

Risk Score =
0.25×Spam +
0.20×Scam +
0.20×ForwardRisk +
0.20×MediaRisk +
0.15×UnknownSender

---

# 8. Must Have Scope

- Data Loader
- Multimodal Processing
- Context Retrieval
- Behavioral Profile
- Behavioral State
- Safety Engine
- Evidence Retrieval
- Decision Card
- LLM Router
- output.csv generation

---

# 9. Nice to Have

- Personalized Confidence
- Counterfactual Reasoning
- Decision Memory
- Explainability Dashboard
- Performance Optimization

---

# 10. Engineering Rules

- One module at a time.
- Test every module immediately.
- No architecture changes.
- Production-quality code.
- Type hints, docstrings and logging required.
- LLM is the reasoning engine, not the computation engine.
