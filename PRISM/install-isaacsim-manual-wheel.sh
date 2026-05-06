#!/bin/bash
# Isaac Sim 离线安装脚本
# 手动下载wheel文件后使用

# 避免根分区空间不足
export TMPDIR=/home/PRISM/data/tmp
export TEMP=/home/PRISM/data/tmp
export TMP=/home/PRISM/data/tmp
mkdir -p "$TMPDIR"

echo "=========================================="
echo "Isaac Sim 离线安装指南"
echo "=========================================="
echo ""
echo "如果自动安装持续失败，请使用以下方法："
echo ""
echo "方法1: 手动下载wheel文件"
echo "----------------------------------------"
echo "1. 在浏览器中下载以下文件（约3GB）："
echo "   https://pypi.nvidia.com/isaacsim-extscache-kit/isaacsim_extscache_kit-5.1.0.0-cp311-none-manylinux_2_35_x86_64.whl"
echo ""
echo "2. 保存到: /home/PRISM/data/tmp/isaacsim_extscache_kit-5.1.0.0-cp311-none-manylinux_2_35_x86_64.whl"
echo ""
echo "3. 运行以下命令安装："
echo "   cd /home/PRISM/PRISM/ProtocolGenerator/Code"
echo "   python3.11 -m venv .venv-isaacsim"
echo "   source .venv-isaacsim/bin/activate"
echo "   pip install --upgrade pip"
echo "   pip install /home/PRISM/data/tmp/isaacsim_extscache_kit-5.1.0.0-cp311-none-manylinux_2_35_x86_64.whl"
echo "   pip install --extra-index-url https://pypi.nvidia.com/ isaacsim==5.1.0.0"
echo ""
echo "方法2: 使用国内镜像"
echo "----------------------------------------"
echo "如果你有NVIDIA PyPI的国内镜像，可以设置："
echo "   pip config set global.extra-index-url 'https://your-mirror-url/nvidia-pypi/'"
echo ""
echo "方法3: 使用Docker容器"
echo "----------------------------------------"
echo "使用官方的Isaac Sim Docker镜像："
echo "   docker pull nvcr.io/nvidia/isaac-sim:5.1.0"
echo ""
echo "方法4: 跳过Isaac Sim"
echo "----------------------------------------"
echo "如果只是测试Stage 1，可以暂时跳过Isaac Sim："
echo "   cd /home/PRISM/PRISM"
echo "   source setup_env.sh"
echo "   cd ProtocolPlanner"
echo "   python run_stage1.py --experiment pcr --stage1-only"
echo ""
