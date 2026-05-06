#!/bin/bash
# Isaac Sim 手动安装脚本
# 用法: bash install-isaacsim-manual.sh

set -e

# 避免根分区空间不足
export TMPDIR=/home/PRISM/data/tmp
export TEMP=/home/PRISM/data/tmp
export TMP=/home/PRISM/data/tmp
mkdir -p "$TMPDIR"

echo "=========================================="
echo "Isaac Sim 手动安装"
echo "=========================================="
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/ProtocolGenerator/Code"

# 检查Python 3.11
if ! command -v python3.11 &> /dev/null; then
    echo "错误: Python 3.11 未找到"
    echo "请先安装Python 3.11:"
    echo "  conda create -n py311 python=3.11"
    echo "  conda activate py311"
    exit 1
fi

PYTHON_VERSION=$(python3.11 --version)
echo "✓ 找到 $PYTHON_VERSION"

# 删除旧的虚拟环境
if [ -d ".venv-isaacsim" ]; then
    echo ""
    echo "发现旧的虚拟环境，删除中..."
    rm -rf .venv-isaacsim
fi

# 创建虚拟环境
echo ""
echo "创建虚拟环境..."
python3.11 -m venv .venv-isaacsim

# 激活虚拟环境
source .venv-isaacsim/bin/activate

# 升级pip
echo ""
echo "升级pip..."
pip install --upgrade pip setuptools wheel

# 安装Isaac Sim
echo ""
echo "=========================================="
echo "开始安装 Isaac Sim 5.1.0"
echo "这可能需要10-30分钟，取决于网速"
echo "=========================================="
echo ""

pip install --extra-index-url https://pypi.nvidia.com/ \
    isaacsim[all,extscache]==5.1.0

# 安装其他依赖
echo ""
echo "安装其他依赖..."
if [ -f "requirements-isaacsim.in" ]; then
    pip install -r requirements-isaacsim.in
fi

# 验证安装
echo ""
echo "验证安装..."
python -c "import isaacsim; print('✓ Isaac Sim 安装成功！')" || {
    echo "✗ Isaac Sim 安装验证失败"
    exit 1
}

deactivate

echo ""
echo "=========================================="
echo "✓ Isaac Sim 安装完成"
echo "=========================================="
echo ""
echo "激活环境:"
echo "  cd /home/PRISM/PRISM/ProtocolGenerator/Code"
echo "  source .venv-isaacsim/bin/activate"
echo ""
