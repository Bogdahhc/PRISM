#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Deactivate any active Python virtualenv so conda's python takes precedence
if [ -n "$VIRTUAL_ENV" ]; then
    venv_bin="$VIRTUAL_ENV/bin"
    VIRTUAL_ENV="" PATH="$(echo ":$PATH:" | sed "s|:$venv_bin:|:|g" | sed 's/^://;s/:$//')" \
        export PATH VIRTUAL_ENV
    hash -r 2>/dev/null
fi

# Activate Isaac Sim environment via conda (.venv-isaacsim is a conda env bind mount)
if [ -d "/home/hehaochen/anaconda3/envs/isaacsim" ]; then
    eval "$(conda shell.bash hook 2>/dev/null)"
    conda activate isaacsim
else
    echo "Error: Isaac Sim conda environment not found"
    echo "Run ./setup-isaacsim.sh first."
    return 1
fi

# Add project root to PYTHONPATH for package imports (e.g., from slcore.robots.common import ...)
export PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH"

# Accept the EULA on behalf of AI agents
export OMNI_KIT_ACCEPT_EULA=YES
