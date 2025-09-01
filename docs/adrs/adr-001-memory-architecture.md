# ADR-001: Adaptive Memory Architecture

**Status:** Accepted  
**Date:** 2025-09-01

## Context
Our multi-agent marketing system requires memory to track:
- Short-term context (current conversation)
- Long-term customer history
- Episodic memory for successful patterns
- Semantic knowledge graph

## Decision
- Use **SQLite** for short-term and long-term memory (simple, file-based for development)
- Use **CSV logs** for episodic memory initially, then upgrade to SQLite
- Use **NetworkX** for semantic memory graph

## Consequences
- Easy to prototype locally
- Can scale later to PostgreSQL + Neo4j
