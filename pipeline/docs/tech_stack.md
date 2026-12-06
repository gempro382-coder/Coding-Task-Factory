# Technology Stack: Automated Coding Task Factory

## Core Frameworks & Languages
- **Repository**: `colinhacks/zod` (TypeScript)
- **Version**: v4.5.4 (Commit: `e8e206fa33ac5fe7ce20a2beb12d57b1cb3df653`)
- **Package Manager**: **pnpm** v10.12.1 (`NPM_CONFIG_PREFIX=/home/user/.local`)
- **Testing Framework**: **Vitest** ^4.1.5 (Focused config: `/tmp/vt-full.ts`, 130 files / 2110 tests, ~50s)
- **Language**: **TypeScript** ~5.5.4

## Task Factory Pipeline (Automation)
- **Orchestration Language**: **Python 3.13.18**
- **Task Evaluation Framework**: **Harbor** v0.25.0 (`pip install "harbor==0.25.*"`)
- **Pipeline Components**:
  - Git clone & commit pinning (`e8e206fa33ac5fe7ce20a2beb12d57b1cb3df653`)
  - Patch application engine (5 distinct feature tasks: `maxBytes`, `minBytes`, `uniqueBy`, `requiredWhen`, `ignoreCase`, `applyDefaults`)
  - Package generator (Harbor v0.25.x conformant: `instruction.md`, `solution/`, `tests/`, `environment/`, `task.toml`)
  - Validation runner (`harbor run -p <task_dir> -a nop|oracle -k 1 -o <out_dir> --no-delete -y`)

## Validation & Evidence
- **Regression Test Suite**: 130 files / 2110 tests (Green baseline)
- **Feature Test Integration**: Colocated `*.test.ts` for each feature
- **Reward Matrix**:
  - Nop Agent: Reward 0.0 (Regression fail → 0.0)
  - Oracle Agent: Reward 1.0 (All feature tests pass → 1.0; else share)
- **Mutation Testing**: Integrated into pipeline for evidence

## Environment
- **Sandbox**: Linux (Docker not available; local validation via pnpm/vitest)
- **Containerization**: Dockerfile generated per task package (Environment mode: shared/separate)
- **Storage**: Workspace `/home/user/zod-base` (Persisted snapshots)

## Deliverables Generation
- **Solution Deck**: PDF (Built from Google Slides template)
- **Demo Video**: Recorded pipeline execution & task validation
- **GitHub Public Repository**: Link to source code & pipeline
