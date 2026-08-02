# PROJECT_ROADMAP.md

# NeuroRoute Development Roadmap

> This is the final planning document. From this point onward, the project moves into implementation.

---

## Project Rules

- Architecture is frozen.
- Follow ARCHITECTURE.md and IMPLEMENTATION_GUIDE.md.
- Complete one sprint at a time.
- Every sprint must pass a sanity test before moving forward.
- Nice-to-have features are forbidden until all Must-Have features are complete.

---

# Sprint 0 — Project Setup

Status: ☐

Tasks
- ☐ Create repository structure
- ☐ Create Python virtual environment
- ☐ Install dependencies
- ☐ Verify dataset loads

Deliverable
- Project runs without errors.

---

# Sprint 1 — Data Loader

Status: ☐

Tasks
- ☐ RepositoryData model
- ☐ Load all CSVs
- ☐ Validate schemas
- ☐ Build indexes
- ☐ Sanity test

Deliverable
- RepositoryData object available.

---

# Sprint 2 — Context Retrieval

Status: ☐

Tasks
- ☐ ContextBundle model
- ☐ User retrieval
- ☐ Group retrieval
- ☐ Business retrieval
- ☐ History retrieval
- ☐ Tests

Deliverable
- ContextBundle generated for any message.

---

# Sprint 3 — Adaptive Behavioral Intelligence Engine (ABIE)

Status: ☐

Tasks
- ☐ BehaviorProfile
- ☐ BehaviorState
- ☐ Family Priority
- ☐ Promotion Affinity
- ☐ Business Trust
- ☐ Notification Fatigue
- ☐ Trust Score
- ☐ Tests

Deliverable
- Behavioral profile and state generated.

---

# Sprint 4 — Multimodal Processing

Status: ☐

Tasks
- ☐ OCR pipeline
- ☐ Image summary
- ☐ Voice transcription
- ☐ MediaSummary
- ☐ Tests

Deliverable
- Structured MediaSummary.

---

# Sprint 5 — Safety Engine

Status: ☐

Tasks
- ☐ Spam detection
- ☐ Scam detection
- ☐ Business trust validation
- ☐ Forward risk
- ☐ Media risk
- ☐ RiskAssessment
- ☐ Tests

Deliverable
- RiskAssessment object.

---

# Sprint 6 — Evidence Retrieval

Status: ☐

Tasks
- ☐ Similar message retrieval
- ☐ Same sender retrieval
- ☐ Same group retrieval
- ☐ Same business retrieval
- ☐ Top evidence IDs
- ☐ Tests

Deliverable
- Evidence object.

---

# Sprint 7 — Decision Card

Status: ☐

Tasks
- ☐ DecisionCard model
- ☐ Builder implementation
- ☐ Validation
- ☐ Tests

Deliverable
- Complete DecisionCard.

---

# Sprint 8 — LLM Router

Status: ☐

Tasks
- ☐ Prompt
- ☐ LLM integration
- ☐ Action
- ☐ Message type
- ☐ Reason
- ☐ Tests

Deliverable
- Structured prediction.

---

# Sprint 9 — Output Writer

Status: ☐

Tasks
- ☐ CSV writer
- ☐ Required column order
- ☐ End-to-end test

Deliverable
- output.csv

---

# Final Validation Checklist

- ☐ All messages processed
- ☐ Correct CSV format
- ☐ Architecture followed
- ☐ Tests passed
- ☐ README updated
- ☐ Ready for submission

---

# Nice-to-Have (Only After Core Completion)

- ☐ Personalized confidence
- ☐ Counterfactual reasoning
- ☐ Decision memory
- ☐ Explainability dashboard
- ☐ Performance optimization

