#!/bin/bash
# PRISM Environment Setup Script
# This script configures environment variables for PRISM
# Usage: source setup_env.sh

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

echo "================================"
echo "PRISM Environment Setup"
echo "================================"
echo ""
echo "PRISM directory: $SCRIPT_DIR"

# Add to bashrc if not already present
if ! grep -q "PRISM_HOME=" ~/.bashrc; then
    echo ""
    echo "Adding environment variables to ~/.bashrc..."

    cat >> ~/.bashrc << 'EOF'

# PRISM Environment
export PRISM_HOME=/home/PRISM/PRISM
export PATH=$PRISM_HOME:$PATH

# Python Path (for module imports)
export PYTHONPATH=$PRISM_HOME/ProtocolPlanner:$PRISM_HOME/ProtocolGenerator/Code:$PYTHONPATH

# Avoid root partition (/dev/sda7) - use /home/PRISM/data on /home partition
export TMPDIR=/home/PRISM/data/tmp
export TEMP=/home/PRISM/data/tmp
export TMP=/home/PRISM/data/tmp
EOF

    echo "✓ Environment variables added to ~/.bashrc"
else
    echo "✓ PRISM_HOME already configured in ~/.bashrc"
fi

# Export for current session
export PRISM_HOME=$SCRIPT_DIR
export PATH=$PRISM_HOME:$PATH
export PYTHONPATH=$PRISM_HOME/ProtocolPlanner:$PRISM_HOME/ProtocolGenerator/Code:$PYTHONPATH
export OMNI_KIT_ACCEPT_EULA=YES

# Avoid root partition (/dev/sda7) - use /home/PRISM/data on /home partition
export TMPDIR=/home/PRISM/data/tmp
export TEMP=/home/PRISM/data/tmp
export TMP=/home/PRISM/data/tmp
mkdir -p "$TMPDIR"

echo ""
echo "Current session environment:"
echo "  PRISM_HOME=$PRISM_HOME"
echo "  PYTHONPATH includes:"
echo "    - $PRISM_HOME/ProtocolPlanner"
echo "    - $PRISM_HOME/ProtocolGenerator/Code"
echo ""
echo "================================"
echo "✓ PRISM environment configured"
echo "================================"
echo ""
echo "To apply changes in new terminals, run:"
echo "  source ~/.bashrc"
echo ""
echo "To verify installation, run:"
echo "  bash check_dependencies.sh"
