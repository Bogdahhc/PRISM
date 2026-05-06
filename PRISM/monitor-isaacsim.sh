#!/bin/bash
# Isaac Sim 安装监控脚本

# 日志目录在 /home 分区
LOG_DIR=/home/PRISM/data/tmp
LOG_FILE=$LOG_DIR/isaacsim_install_robust.log

echo "=========================================="
echo "Isaac Sim 安装监控"
echo "=========================================="
echo ""

# 检查进程是否在运行
if pgrep -f "pip.*isaacsim" > /dev/null; then
    echo "✓ Isaac Sim安装进程正在运行"
    echo ""
    echo "当前进度："
    tail -20 "$LOG_FILE" 2>/dev/null || echo "(日志文件不存在: $LOG_FILE)"
    echo ""
    echo "=========================================="
    echo "持续监控命令："
    echo "  tail -f $LOG_FILE"
    echo ""
    echo "检查进程："
    echo "  ps aux | grep isaacsim"
    echo ""
    echo "预计完成时间: 30-60分钟"
    echo "=========================================="
else
    echo "⚠ 没有检测到Isaac Sim安装进程"
    echo ""
    echo "可能的原因："
    echo "1. 安装已完成"
    echo "2. 安装失败退出"
    echo "3. 进程被终止"
    echo ""
    echo "查看完整日志："
    echo "  cat $LOG_FILE"
    echo ""
    echo "重新安装："
    echo "  bash /home/PRISM/PRISM/install-isaacsim-robust.sh"
fi
