# Forward Deployment RAG Guardrails

A lightweight, verification-first starter harness for deploying Retrieval-Augmented Generation (RAG) inside real enterprise environments — especially when integrating with legacy systems.

## Problem
Most RAG prototypes look strong in demos but fail in production due to ungrounded claims, missing citations, stale legacy schemas, and unchecked latency budgets.

## What This Includes
- Deterministic citation-coverage check (`verify_rag_response`)
- Latency SLA gate for retrieval + generation
- Pre-deployment checklist for reverse-engineering legacy data dependencies

## Quick Start
```bash
python main.py
```
