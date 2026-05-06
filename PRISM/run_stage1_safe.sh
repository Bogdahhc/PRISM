#!/bin/bash
# PRISM Stage 1 运行脚本 - 自动处理代理问题
# 使用方法: bash run_stage1_safe.sh [所有run_stage1.py的参数]

set -e

echo "=========================================="
echo "PRISM Stage 1 - 代理安全启动"
echo "=========================================="
echo ""

# 切换到正确目录
cd /home/PRISM/PRISM/ProtocolPlanner

# 保存原始代理设置
OLD_ALL_PROXY=${ALL_PROXY:-}
OLD_all_proxy=${all_proxy:-}

# 临时禁用SOCKS代理（httpx不支持）
if [ -n "$ALL_PROXY" ] || [ -n "$all_proxy" ]; then
    echo "⚠️  检测到SOCKS代理设置，临时禁用以避免兼容性问题"
    echo "   ALL_PROXY: $ALL_PROXY"
    echo "   all_proxy: $all_proxy"
    echo ""
    echo "✓ HTTP代理保持启用: $http_proxy"
    unset ALL_PROXY all_proxy
fi

echo "运行命令: python run_stage1.py $@"
echo ""

# 运行Stage 1
python run_stage1.py "$@"
EXIT_CODE=$?

# 恢复代理设置
if [ -n "$OLD_ALL_PROXY" ]; then
    export ALL_PROXY="$OLD_ALL_PROXY"
fi
if [ -n "$OLD_all_proxy" ]; then
    export all_proxy="$OLD_all_proxy"
fi

# 返回退出码
exit $EXIT_CODE
