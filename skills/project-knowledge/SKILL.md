---
name: project-knowledge
description: Maintain Memory Tool modules for a codebase. Use during project setup, before implementation and before finishing code changes in projects with this rule, or for module audits and backfills ("모듈 점검", "개발 문서 갱신", "프로젝트 지식 구축").
---

# Project knowledge

Use the target project's Memory Tool configuration and `mt-dev-knowledge` for searches,
authorship, evidence and writing. Respect its recording policy and question sessions.
An audit or setup diagnosis is read-only. Apply setup changes only within the approved scope.
Keep knowledge local. Never copy secrets, personal timeline entries or raw logs into modules.

## Before implementation

1. From the project root, check `mbase show`. Search with `ms "<feature or domain term>"`.
   Check the project overview and relevant files under the resolved base's `modules/`,
   especially when search returns nothing. Check README, docs and applicable tests too.
2. Identify the affected boundary, callers and constraints. Verify claims against current
   code. Track discrepancies for correction. If the base or tools are unavailable, use
   accessible project docs and report the gap. Never initialize another base as a fallback.

## Setup, backfill and audit

Trace a representative flow from an entry point through the major components to a result.
Compare that flow and other key public interfaces against active modules, docs and tests.
Report missing coverage, contradictory claims and broken references with paths and proposed
destinations. Check recent changes and recurring fixes for missing rationale. File age and
file counts alone cannot establish correctness. State which areas you did not inspect.

When writing is authorized, reuse an existing overview or create one with `mmodule create`
as described in `mt-dev-knowledge`. Give it a searchable project-specific title.
Answer “where should I change this behavior and what else must I check?” Include:

- responsibilities and data flow across boundaries, with project-relative entry points
- constraints, their known reasons and tests or commands that verify them
- links to authoritative README/docs sections and deeper modules

Provide the cross-component context missing from scattered references. If a single existing
document already answers the entire question, reuse it and report its path. Never copy it
or create a link-only placeholder. Split off a topic only when it answers a distinct
recurring question. In an empty project defer until the first working flow exists.

## Before finishing development

Compare the actual changes with the relevant explanations, including callers and examples.
If this is the first working flow and no overview exists, run the setup procedure above.
Update affected explanations in the same task when responsibilities, interfaces, invariants,
configuration or verification steps change. Capture confirmed recurring failure causes and
prevention where future maintainers will look. Fix moved references and mark superseded
decisions with links, preserving their history. Leave accurate documents alone.

Read back changed documents, check paths and verify claims against code and test evidence.
Search again for the topic. Report the paths changed, a concrete reason for no change,
or any unresolved gap in the completion summary. Do not create a module for the report.
