# Prototype Brief: Automated Coding Task Factory for Zod v4.5.4

## Overview
This submission enters **Track 1: Coding Task Factory** of the Innodata AI Hackathon. We have built an **automated task-generation pipeline** that produces Harbor v0.25.x conformant task packages for the `colinhacks/zod` repository (TypeScript, Vitest, pnpm).

## Baseline & Validation
- **Repository**: `colinhacks/zod` at verified baseline commit **v4.5.4** (`e8e206fa33ac5fe7ce20a2beb12d57b1cb3df653`).
- **Environment**: pnpm 10.12.1, Vitest ^4.1.5, TypeScript ~5.5.4.
- **Regression Baseline**: Full v4 suite passes (130 test files / 2110 tests, ~50s) using focused Vitest config.
- **Harbor Framework**: v0.25.0 integrated via Python pipeline.

## Feature Tasks (5 Distinct Substantive Features)
The pipeline generates 5 distinct feature-development tasks (new behavior, not upstream) covering core schemas, classic API, errors, and mini domains. The selected candidates (verified absent upstream) are:

1. **`maxBytes` / `minBytes` (Core Schemas/Checks)**
   - *Feature*: Byte-length validation for strings/buffers (distinct from UTF-16 unit length).
   - *Domain*: `packages/zod/src/v4/core/checks.ts` & `schemas.ts`.

2. **`uniqueBy` (Classic API / Array/Object)**
   - *Feature*: Validation that elements in an array or keys in an object are unique based on a selector function.
   - *Domain*: `packages/zod/src/v4/classic/schemas.ts` & `checks.ts`.

3. **`requiredWhen` (Errors / Conditional Logic)**
   - *Feature*: Conditional requirement logic (e.g., `z.string().requiredWhen(conditionSchema)`).
   - *Domain*: `packages/zod/src/v4/core/schemas.ts` & `errors.ts`.

4. **`ignoreCase` (Mini / String Transforms)**
   - *Feature*: Case-insensitive matching/transformation integrated into string checks.
   - *Domain*: `packages/zod/src/v4-mini/` & `core/checks.ts`.

5. **`applyDefaults` (Core Schemas / Prefault)**
   - *Feature*: Recursive default application during parsing (extending `prefault` mechanism).
   - *Domain*: `packages/zod/src/v4/core/parse.ts` & `schemas.ts`.

## Automated Pipeline
The Python factory pipeline:
1. Clones Zod at pinned commit `e8e206fa33ac5fe7ce20a2beb12d57b1cb3df653`.
2. Applies reference patches for each feature task.
3. Generates packages containing:
   - `instruction.md` (Solver visible)
   - `solution/` (Reference patch / `solve.sh`)
   - `tests/` (Feature tests + regression tests + `fail_to_pass.json` / `pass_to_pass.json` / `test.sh`)
   - `environment/` (Dockerfile)
   - `task.toml` (Metadata, base_commit, licensing)
4. Computes f2p/p2p rewards via Harbor validation matrix (`harbor run`).

## Deliverables
- 5 Harbor-conformant task packages.
- Technical explanation doc & solution deck (PDF).
- Demo video & GitHub public repository link.
- Validation evidence (test logs, mutation testing).

## Judging Criteria Alignment
- **Implementation/Repeatability**: Automated pipeline ensures 100% repeatability.
- **Validity/Validation Evidence**: Harbor reward formula (0.0 Nop / 1.0 Oracle) validated locally.
- **Task Quality/Novelty**: 5 distinct features absent upstream, covering diverse Zod domains.
