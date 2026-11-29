---
name: frg-architecture-delivery
description: Reconstruct Forge architecture, cross-repository interfaces, development and delivery paths, and test coverage as evidence-backed engineering documentation.
---

# Architecture and engineering discovery

Technical lead owns `models/architecture/`; delivery engineer reconstructs development/build/test/release workflows. Use pinned source baselines and the shared evidence procedure. Build a repository/component responsibility map before detailed implementation analysis. Distinguish logical functions from deployable components; connect both to DFD process IDs.

Document system boundary, component responsibilities, public contracts, events, stores, external owners and cross-repo coupling. For an interface record caller/provider, schema/version, transport, authentication reference without secrets, error/retry/idempotency behaviour and claim links. Identify implementation evidence versus assumptions. Add deployment/environment views only from infrastructure/configuration or operational evidence; a pipeline definition does not prove that it ran or deployed successfully.

Trace a representative change from local setup through build, checks, artifact creation, release and environment promotion. Record commands from repo guidance/CI, required tools, ownership, test data constraints, approval gates and rollback references. Do not execute deployments, mutate systems or install dependencies merely to document them. Classify commands as read from source, safely tried, or unverified. Preserve the project's actual process rather than imposing an imagined ideal workflow.

Map business rules and DFD processes to unit, contract, integration and end-to-end tests where present. Record test location, assertion/purpose, inspected versus executed evidence and important gaps. A test file or coverage percentage alone does not prove the required behaviour. Capture failure/recovery paths and observability relevant to diagnosis. Security reviewer checks trust boundaries, access, secrets handling, sensitive data flows and dependency findings with applicability evidence; avoid unsupported vulnerability claims.

Deliver linked context/component/deployment views as appropriate, interface catalogue, engineering setup and delivery guide, test map, and architecture decision register. Existing documented decisions retain sources and status; inferred rationale is a hypothesis, not an accepted ADR. Independent code/security review samples critical paths and confirms the document can support impact analysis for one concrete change.
