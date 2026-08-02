# IMPLEMENTATION_GUIDE.md

# NeuroRoute Implementation Guide

This document defines how any AI coding agent (Antigravity, Claude Code, Codex, Cursor, Copilot, etc.) must behave while implementing NeuroRoute.

## Mission

Implement the architecture exactly as specified in `ARCHITECTURE.md`.

The objective is **not** to redesign the system. The objective is to build it faithfully, incrementally, and with production-quality code.

---

# Non-Negotiable Rules

1. Read `ARCHITECTURE.md` before making any code changes.
2. The architecture is frozen. Do not introduce new modules, pipelines, or abstractions.
3. Implement only the requested sprint/module.
4. Do not modify unrelated files.
5. Never replace deterministic logic with LLM reasoning.
6. If requirements are ambiguous, stop and ask instead of inventing behavior.

---

# Engineering Standards

Every public function must include:
- Type hints
- Docstrings
- Logging
- Small, focused responsibility

Avoid:
- Global state
- Magic numbers
- Hardcoded paths
- Duplicate logic

---

# Module Workflow

For every module:

1. Read module specification.
2. Implement.
3. Add minimal unit/sanity test.
4. Run test.
5. Fix issues.
6. Commit mentally complete before moving on.

Never implement multiple modules together.

---

# Data Contracts

Modules communicate only through the typed models defined in `ARCHITECTURE.md`.

Never pass raw dictionaries where a model exists.

---

# LLM Rules

The LLM may:
- classify
- reason
- generate explanations

The LLM must NOT:
- calculate behavioral metrics
- calculate trust
- calculate risk
- retrieve history
- parse CSVs directly

The LLM receives only a DecisionCard.

---

# Sprint Order

Sprint 1: Data Loader

Sprint 2: Context Retrieval

Sprint 3: Behavioral Intelligence Engine

Sprint 4: Safety Engine

Sprint 5: Evidence Retrieval

Sprint 6: Decision Card Builder

Sprint 7: LLM Router

Sprint 8: Output Writer

Do not skip ahead.

---

# Coding Style

- Python 3.11+
- Dataclasses (or Pydantic if explicitly requested)
- pathlib for paths
- pandas for datasets
- logging module for logs
- Small reusable functions
- Explicit error handling

---

# Success Criteria

A sprint is complete only if:
- Code runs
- Tests pass
- Module output matches its contract
- No unrelated files were modified

If these conditions are not met, do not continue to the next sprint.
