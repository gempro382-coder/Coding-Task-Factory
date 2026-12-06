#!/bin/bash
# Harbor validation script for Innodata AI Hackathon
# Usage: ./validate.sh <task_dir>

TASK_DIR=$1
OUT_DIR="${TASK_DIR}/out"
mkdir -p "$OUT_DIR"

# Nop Agent Validation (Reward 0.0)
echo "Running Nop Agent validation..."
/tmp/hv/bin/harbor run -p "$TASK_DIR" -a nop -k 1 -o "$OUT_DIR" --no-delete -y

# Oracle Agent Validation (Reward 1.0)
echo "Running Oracle Agent validation..."
/tmp/hv/bin/harbor run -p "$TASK_DIR" -a oracle -k 1 -o "$OUT_DIR" --no-delete -y

echo "Validation complete. Check $OUT_DIR for logs and rewards."
