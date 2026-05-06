#!/bin/bash
# Combines prompt_base.md with a workflow description and runs Claude Code
# to autonomously generate and test protocol files in the simulation.
#
# Usage:
#   ./run_agent.sh [--direct] <path-to-workflow-description>
#   ./run_agent.sh projects/prism/prompt_workflow.md
#   ./run_agent.sh --direct projects/prism/prompt_workflow.md
#
# Default mode follows the PRISM Stage 2 flow:
#   prompt_base.md + prompt_workflow.md -> prompt.md -> Claude Code agent
# The agent is expected to generate/update OT-2 protocol files and workflow
# YAML, then run projects/prism/run.sh for Isaac Sim validation.
#
# --direct skips Claude Code generation and directly runs the current
# projects/prism simulation files. This is useful for validating an already
# generated protocol, but is not the full PRISM generation flow.

set -euo pipefail

DIRECT_MODE=0

if [ "${1:-}" = "--direct" ]; then
    DIRECT_MODE=1
    shift
fi

if [ -z "${1:-}" ] || [ "${1:-}" = "-h" ] || [ "${1:-}" = "--help" ]; then
    echo "Usage: $0 [--direct] <path-to-workflow-description>"
    echo ""
    echo "  Default mode:  Combine prompt_base.md + workflow, run Claude Code agent"
    echo "  --direct mode: Skip agent, run simulation with existing project files"
    echo ""
    echo "Example:"
    echo "  $0 projects/prism/prompt_workflow.md"
    echo "  $0 --direct projects/prism/prompt_workflow.md"
    exit 1
fi

WORKFLOW_FILE="$1"

if [ ! -f "$WORKFLOW_FILE" ]; then
    echo "Error: Workflow description not found at $WORKFLOW_FILE"
    exit 1
fi

if [ "$DIRECT_MODE" -eq 1 ]; then
    echo "=== Direct simulation mode (skipping Claude Code agent) ==="
    bash projects/prism/run.sh
    exit $?
fi

PROMPT_BASE="projects/prism/prompt_base.md"
PROMPT_OUTPUT="projects/prism/prompt.md"

if [ ! -f "$PROMPT_BASE" ]; then
    echo "Error: prompt_base.md not found at $PROMPT_BASE"
    exit 1
fi

if ! command -v claude >/dev/null 2>&1; then
    echo "Error: Claude Code CLI not found on PATH"
    exit 1
fi

cat "$PROMPT_BASE" > "$PROMPT_OUTPUT"
echo "" >> "$PROMPT_OUTPUT"
cat "$WORKFLOW_FILE" >> "$PROMPT_OUTPUT"
cat >> "$PROMPT_OUTPUT" <<'EOF'

---

# Autonomous execution directive

You are running in a non-interactive automation context. Do not summarize this
prompt and do not ask whether to proceed. Proceed immediately with the task:

1. Generate or update the required OT-2 Python protocol file(s) in
   `projects/prism/`.
2. Generate or update the required WEI-format workflow YAML file in
   `projects/prism/`.
3. Run `bash projects/prism/run.sh` from the `ProtocolGenerator/Code`
   directory to execute the Isaac Sim + MADSci simulation.
4. If the simulation fails, inspect the log paths printed in the run summary,
   fix only the necessary protocol/YAML issues, and rerun the simulation.
5. Stop only when the workflow succeeds or when there is a concrete
   environment blocker that prevents further progress. In the blocker case,
   report the exact command, log path, and error.
EOF

echo "Combined prompt written to $PROMPT_OUTPUT"
echo "Launching Claude Code..."

# Pass the combined file contents as the non-interactive prompt. Passing only
# the file path causes Claude Code to summarize the file instead of executing
# the requested protocol generation and simulation loop.
claude --permission-mode bypassPermissions --dangerously-skip-permissions -p "$(cat "$PROMPT_OUTPUT")"
