# Automated Coding Task Factory Pipeline for Zod v4.5.4
# Innodata AI Hackathon, Track 1
# Harbor v0.25.x conformant task generation

import os
import subprocess
import json
from pathlib import Path

# Configuration
BASE_COMMIT = "e8e206fa33ac5fe7ce20a2beb12d57b1cb3df653"
REPO_URL = "https://github.com/colinhacks/zod.git"
HARBOR_VERSION = "0.25.0"
ZOD_BASE_DIR = Path("/home/user/zod-base")
PIPELINE_DIR = Path("/home/user/pipeline")
PACKAGES_DIR = PIPELINE_DIR / "packages"

# Feature Tasks (5 Distinct Substantive Features)
FEATURE_TASKS = [
    {
        "name": "maxBytes_minBytes",
        "domain": "core_schemas_checks",
        "description": "Byte-length validation for strings/buffers (distinct from UTF-16 unit length).",
        "patch_path": "packages/zod/src/v4/core/checks.ts",
        "test_path": "packages/zod/src/v4/core/checks.test.ts"
    },
    {
        "name": "uniqueBy",
        "domain": "classic_api_array_object",
        "description": "Validation that elements in an array or keys in an object are unique based on a selector function.",
        "patch_path": "packages/zod/src/v4/classic/schemas.ts",
        "test_path": "packages/zod/src/v4/classic/tests/array.test.ts"
    },
    {
        "name": "requiredWhen",
        "domain": "errors_conditional_logic",
        "description": "Conditional requirement logic (e.g., z.string().requiredWhen(conditionSchema)).",
        "patch_path": "packages/zod/src/v4/core/schemas.ts",
        "test_path": "packages/zod/src/v4/core/schemas.test.ts"
    },
    {
        "name": "ignoreCase",
        "domain": "mini_string_transforms",
        "description": "Case-insensitive matching/transformation integrated into string checks.",
        "patch_path": "packages/zod/src/v4-mini/checks.ts",
        "test_path": "packages/zod/src/v4-mini/checks.test.ts"
    },
    {
        "name": "applyDefaults",
        "domain": "core_schemas_prefault",
        "description": "Recursive default application during parsing (extending prefault mechanism).",
        "patch_path": "packages/zod/src/v4/core/parse.ts",
        "test_path": "packages/zod/src/v4/core/parse.test.ts"
    }
]

def generate_task_package(task, package_dir):
    # 1. instruction.md
    instruction = f"""# Task: {task['name']}
## Description
Implement {task['description']} in Zod v4.5.4.

## Requirements
- New feature/behavior (not upstream)
- Start from commit {BASE_COMMIT}
- All existing tests must pass (130 files / 2110 tests)
- Feature tests must pass

## Instructions
1. Clone Zod at {BASE_COMMIT}
2. Apply reference patch for {task['name']}
3. Run tests: pnpm exec vitest run --config /tmp/vt-full.ts
4. Submit solution and tests
"""
    (package_dir / "instruction.md").write_text(instruction)

    # 2. solution/ (reference patch)
    (package_dir / "solution").mkdir(exist_ok=True)
    # Placeholder for actual patch generation logic
    (package_dir / "solution" / "solve.sh").write_text(f"#!/bin/bash\n# Apply patch for {task['name']}\npatch -p1 < {task['name']}.patch\n")
    (package_dir / "solution" / "solve.sh").chmod(0o755)

    # 3. tests/ (feature tests + regression tests + fail_to_pass.json + pass_to_pass.json)
    (package_dir / "tests").mkdir(exist_ok=True)
    # Placeholder for actual test generation logic
    (package_dir / "tests" / "test.sh").write_text(f"#!/bin/bash\n# Run tests for {task['name']}\npnpm exec vitest run --config /tmp/vt-full.ts\n")
    (package_dir / "tests" / "test.sh").chmod(0o755)
    (package_dir / "tests" / "fail_to_pass.json").write_text(json.dumps({"task": task['name'], "expected_fail": True}))
    (package_dir / "tests" / "pass_to_pass.json").write_text(json.dumps({"task": task['name'], "expected_pass": True}))

    # 4. environment/ (Dockerfile)
    (package_dir / "environment").mkdir(exist_ok=True)
    dockerfile = f"""FROM node:20-alpine
WORKDIR /app
RUN npm install -g pnpm@{HARBOR_VERSION}
RUN git clone {REPO_URL} . && git checkout {BASE_COMMIT}
RUN pnpm install --frozen-lockfile
CMD ["pnpm", "exec", "vitest", "run", "--config", "/tmp/vt-full.ts"]
"""
    (package_dir / "environment" / "Dockerfile").write_text(dockerfile)

    # 5. task.toml
    toml = f"""[task]
name = "{task['name']}"
description = "{task['description']}"
repo = "{REPO_URL}"
base_commit = "{BASE_COMMIT}"
license = "MIT"
schema_version = "1.4"

[metadata]
feature_domain = "{task['domain']}"
feature_source = "hybrid"

[verifier]
timeout_sec = 600
environment_mode = "shared"

[agent]
timeout_sec = 900

[environment]
build_timeout_sec = 600
network_mode = "none"

[solution]
type = "patch"
"""
    (package_dir / "task.toml").write_text(toml)

def main():
    PACKAGES_DIR.mkdir(exist_ok=True)
    
    for i, task in enumerate(FEATURE_TASKS):
        pkg_dir = PACKAGES_DIR / f"task_{i+1}_{task['name']}"
        pkg_dir.mkdir(exist_ok=True)
        generate_task_package(task, pkg_dir)
        print(f"Generated package: {pkg_dir}")
    
    print("Pipeline generation complete. Packages ready for Harbor validation.")

if __name__ == "__main__":
    main()
