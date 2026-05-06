#!/bin/bash
# Isaac Sim 增强安装脚本 - 带重试机制
# 用于解决网络连接问题

set -e

# 避免根分区 (/dev/sda7) 空间不足，将临时文件放在 /home 分区
export TMPDIR=/home/PRISM/data/tmp
export TEMP=/home/PRISM/data/tmp
export TMP=/home/PRISM/data/tmp
mkdir -p "$TMPDIR"

echo "=========================================="
echo "Isaac Sim 增强安装（带重试机制）"
echo "=========================================="
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/ProtocolGenerator/Code"

# 清理旧环境
if [ -d ".venv-isaacsim" ]; then
    echo "删除旧的虚拟环境..."
    rm -rf .venv-isaacsim
fi

# 创建虚拟环境
echo ""
echo "创建虚拟环境 (Python 3.11)..."
python3.11 -m venv .venv-isaacsim

# 激活虚拟环境
source .venv-isaacsim/bin/activate

# 升级pip
echo ""
echo "升级pip..."
pip install --upgrade pip setuptools wheel

# 配置pip增加重试和超时
echo ""
echo "配置pip重试机制..."
pip config set global.timeout 1000
pip config set global.retries 10

# 安装Isaac Sim - 分步安装避免大文件下载失败
echo ""
echo "=========================================="
echo "开始安装 Isaac Sim 5.1.0"
echo "=========================================="
echo ""
echo "提示: 这将分多步安装，每步都会重试"
echo "预计总时间: 30-60分钟（取决于网速）"
echo ""

# 第1步: 安装基础包
echo "第1步: 安装基础依赖..."
pip install --extra-index-url https://pypi.nvidia.com/ \
    numpy requests urllib3 || {
    echo "第1步失败，重试中..."
    sleep 5
    pip install --extra-index-url https://pypi.nvidia.com/ \
        numpy requests urllib3
}

# 第2步: 安装torch（Isaac Sim依赖）
echo ""
echo "第2步: 安装PyTorch..."
pip install torch==2.7.0 torchvision==0.22.0 --index-url https://download.pytorch.org/whl/cu126 || {
    echo "PyTorch安装失败，尝试从默认源安装..."
    pip install torch==2.7.0 torchvision==0.22.0
}

# 第3步: 安装Isaac Sim核心（带重试）
echo ""
echo "第3步: 安装Isaac Sim核心包..."
echo "这是最大的包（~3GB），可能需要多次重试"

MAX_RETRIES=5
RETRY_COUNT=0
INSTALL_SUCCESS=false

while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    RETRY_COUNT=$((RETRY_COUNT + 1))
    echo ""
    echo "尝试 $RETRY_COUNT/$MAX_RETRIES..."

    if pip install --extra-index-url https://pypi.nvidia.com/ \
        isaacsim==5.1.0.0 --no-deps; then
        INSTALL_SUCCESS=true
        break
    else
        echo "安装失败，等待10秒后重试..."
        sleep 10
        # 清理可能的部分下载
        rm -rf ~/.cache/pip/http
    fi
done

if [ "$INSTALL_SUCCESS" = false ]; then
    echo ""
    echo "✗ Isaac Sim核心包安装失败"
    echo "请检查网络连接并手动运行:"
    echo "  pip install --extra-index-url https://pypi.nvidia.com/ isaacsim==5.1.0.0"
    exit 1
fi

# 第4步: 安装Isaac Sim扩展
echo ""
echo "第4步: 安装Isaac Sim扩展..."

RETRY_COUNT=0
EXT_SUCCESS=false

while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    RETRY_COUNT=$((RETRY_COUNT + 1))
    echo ""
    echo "尝试 $RETRY_COUNT/$MAX_RETRIES..."

    if pip install --extra-index-url https://pypi.nvidia.com/ \
        'isaacsim[all,extscache]==5.1.0.0'; then
        EXT_SUCCESS=true
        break
    else
        echo "扩展安装失败，等待10秒后重试..."
        sleep 10
        rm -rf ~/.cache/pip/http
    fi
done

if [ "$EXT_SUCCESS" = false ]; then
    echo ""
    echo "⚠ Isaac Sim扩展安装失败"
    echo "核心包已安装，但扩展可能缺失"
    echo "你可以稍后手动安装扩展:"
    echo "  pip install --extra-index-url https://pypi.nvidia.com/ 'isaacsim[extscache]==5.1.0.0'"
fi

# 第5步: 安装其他依赖
echo ""
echo "第5步: 安装其他依赖..."
if [ -f "requirements-isaacsim.in" ]; then
    pip install -r requirements-isaacsim.in || {
        echo "某些依赖安装失败，但Isaac Sim核心已安装"
    }
fi

# 验证安装
echo ""
echo "验证安装..."
if python -c "import isaacsim; print('✓ Isaac Sim安装成功')" 2>/dev/null; then
    echo ""
    echo "=========================================="
    echo "✓ Isaac Sim 安装完成"
    echo "=========================================="
    echo ""
    echo "激活环境:"
    echo "  cd /home/PRISM/PRISM/ProtocolGenerator/Code"
    echo "  source .venv-isaacsim/bin/activate"
    echo ""
else
    echo ""
    echo "⚠ Isaac Sim安装可能不完整"
    echo "请检查错误信息并手动修复"
fi

deactivate
