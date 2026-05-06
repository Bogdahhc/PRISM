#!/bin/bash
# PRISM Dependency Checker
# This script checks all required dependencies and configurations

echo "================================"
echo "PRISM Dependency Check"
echo "================================"
echo ""

# Check PRISM_HOME
echo "Environment Variables:"
if [ -z "$PRISM_HOME" ]; then
    echo "  ✗ PRISM_HOME not set"
    echo "    Run: source setup_env.sh"
    PRISM_OK=false
else
    echo "  ✓ PRISM_HOME=$PRISM_HOME"
    PRISM_OK=true
fi

# Check if PRISM directory exists
if [ -d "$PRISM_HOME" ]; then
    echo "  ✓ PRISM directory exists"
else
    echo "  ✗ PRISM directory not found at $PRISM_HOME"
fi

# Check Python versions
echo ""
echo "Python Versions:"
if command -v python &> /dev/null; then
    PYTHON_VER=$(python --version 2>&1)
    echo "  System Python: $PYTHON_VER"
else
    echo "  ✗ Python not found"
fi

if command -v python3 &> /dev/null; then
    PYTHON3_VER=$(python3 --version 2>&1)
    echo "  Python3: $PYTHON3_VER"
fi

# Check Conda
echo ""
echo "Conda Environment:"
if command -v conda &> /dev/null; then
    CONDA_VER=$(conda --version 2>&1 | grep -v "Error while loading")
    echo "  ✓ Conda installed: $CONDA_VER"

    # Check for compatible environments
    echo ""
    echo "  Available Conda Environments:"
    conda env list 2>&1 | grep -v "Error while loading" | grep -E "^\w+" | while read line; do
        ENV_NAME=$(echo $line | awk '{print $1}')
        ENV_PATH=$(echo $line | awk '{print $2}')
        if [ -f "$ENV_PATH/bin/python" ]; then
            PY_VER=$($ENV_PATH/bin/python --version 2>&1 | awk '{print $2}')
            echo "    - $ENV_NAME (Python $PY_VER)"
        fi
    done
else
    echo "  ℹ Conda not found (optional but recommended)"
fi

# Check Stage 1 dependencies
echo ""
echo "Stage 1 Dependencies:"
if [ -f "$PRISM_HOME/ProtocolPlanner/requirements.txt" ]; then
    echo "  ✓ requirements.txt found"

    # Check if installed
    if python -c "import openai" 2>/dev/null; then
        echo "  ✓ openai package installed"
    else
        echo "  ✗ openai package not installed"
    fi

    if python -c "import anthropic" 2>/dev/null; then
        echo "  ✓ anthropic package installed"
    else
        echo "  ✗ anthropic package not installed"
    fi

    if python -c "import google.generativeai" 2>/dev/null; then
        echo "  ✓ google-generativeai package installed"
    else
        echo "  ✗ google-generativeai package not installed"
    fi
else
    echo "  ✗ ProtocolPlanner/requirements.txt not found"
fi

# Check Stage 2 virtual environments
echo ""
echo "Stage 2 Virtual Environments:"
if [ -n "$PRISM_HOME" ]; then
    CODE_DIR="$PRISM_HOME/ProtocolGenerator/Code"

    if [ -d "$CODE_DIR/.venv-isaacsim" ]; then
        echo "  ✓ .venv-isaacsim exists"
        if [ -f "$CODE_DIR/.venv-isaacsim/bin/python" ]; then
            PY_VER=$($CODE_DIR/.venv-isaacsim/bin/python --version 2>&1)
            echo "    Python: $PY_VER"
        fi
    else
        echo "  ✗ .venv-isaacsim not found"
        echo "    Run: cd $CODE_DIR && ./setup-isaacsim.sh"
    fi

    if [ -d "$CODE_DIR/.venv-madsci" ]; then
        echo "  ✓ .venv-madsci exists"
        if [ -f "$CODE_DIR/.venv-madsci/bin/python" ]; then
            PY_VER=$($CODE_DIR/.venv-madsci/bin/python --version 2>&1)
            echo "    Python: $PY_VER"
        fi
    else
        echo "  ✗ .venv-madsci not found"
        echo "    Run: cd $CODE_DIR && ./setup-madsci.sh"
    fi
fi

# Check Docker
echo ""
echo "Docker (for MADSci Services):"
if command -v docker &> /dev/null; then
    DOCKER_VER=$(docker --version)
    echo "  ✓ Docker installed: $DOCKER_VER"

    if docker ps &> /dev/null 2>&1; then
        echo "  ✓ Docker daemon running"
    else
        echo "  ⚠ Docker daemon not running or no permission"
        echo "    Start with: sudo systemctl start docker"
    fi

    if command -v docker-compose &> /dev/null; then
        COMPOSE_VER=$(docker-compose --version)
        echo "  ✓ Docker Compose installed: $COMPOSE_VER"
    else
        echo "  ✗ Docker Compose not found"
    fi
else
    echo "  ✗ Docker not found (required for Stage 2)"
fi

# Check NVIDIA GPU
echo ""
echo "NVIDIA GPU (for Isaac Sim):"
if command -v nvidia-smi &> /dev/null; then
    echo "  ✓ NVIDIA GPU detected:"
    nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader 2>/dev/null | head -1 | while read line; do
        echo "    $line"
    done

    # Check CUDA
    if command -v nvcc &> /dev/null; then
        CUDA_VER=$(nvcc --version | grep "release" | awk '{print $5}' | sed 's/,//')
        echo "  ✓ CUDA version: $CUDA_VER"
    else
        echo "  ℹ CUDA toolkit not in PATH (may still be available)"
    fi
else
    echo "  ✗ NVIDIA GPU not detected (required for Stage 2)"
    echo "    Isaac Sim requires NVIDIA GPU with CUDA support"
fi

# Check API Keys
echo ""
echo "API Keys (for Stage 1):"
if [ -f "$PRISM_HOME/ProtocolPlanner/.env" ]; then
    echo "  ✓ .env file exists"

    if grep -q "OPENAI_API_KEY=." "$PRISM_HOME/ProtocolPlanner/.env" 2>/dev/null; then
        echo "  ✓ OPENAI_API_KEY configured"
    else
        echo "  ℹ OPENAI_API_KEY not set (optional)"
    fi

    if grep -q "ANTHROPIC_API_KEY=." "$PRISM_HOME/ProtocolPlanner/.env" 2>/dev/null; then
        echo "  ✓ ANTHROPIC_API_KEY configured"
    else
        echo "  ℹ ANTHROPIC_API_KEY not set (optional)"
    fi

    if grep -q "GOOGLE_API_KEY=." "$PRISM_HOME/ProtocolPlanner/.env" 2>/dev/null; then
        echo "  ✓ GOOGLE_API_KEY configured"
    else
        echo "  ℹ GOOGLE_API_KEY not set (optional)"
    fi
else
    echo "  ✗ .env file not found"
    echo "    Create: $PRISM_HOME/ProtocolPlanner/.env"
fi

# Check Claude Code CLI
echo ""
echo "Claude Code CLI (for Stage 2):"
if command -v claude &> /dev/null; then
    echo "  ✓ claude CLI installed"
    CLAUDE_VER=$(claude --version 2>&1 | head -1)
    if [ -n "$CLAUDE_VER" ]; then
        echo "    Version: $CLAUDE_VER"
    fi
else
    echo "  ✗ claude CLI not found (required for Stage 2)"
    echo "    Install from: https://docs.anthropic.com/claude/docs/claude-code"
fi

# Summary
echo ""
echo "================================"
echo "Dependency Check Complete"
echo "================================"
echo ""

if [ "$PRISM_OK" = true ]; then
    echo "✓ Basic setup complete"
    echo ""
    echo "Next steps:"
    echo "  1. Configure API keys in $PRISM_HOME/ProtocolPlanner/.env"
    echo "  2. Install Stage 1 dependencies: pip install -r ProtocolPlanner/requirements.txt"
    echo "  3. For Stage 2, see: $PRISM_HOME/ProtocolGenerator/Code/README.md"
else
    echo "✗ Setup incomplete"
    echo ""
    echo "Run: source setup_env.sh"
fi
