#!/bin/bash
# 快速配置MiniMax Group ID

echo "=========================================="
echo "MiniMax Group ID 配置"
echo "=========================================="
echo ""
echo "请按照以下步骤获取你的Group ID："
echo ""
echo "1. 打开浏览器，访问：https://www.minimaxi.com/"
echo "2. 登录你的MiniMax账户"
echo "3. 点击右上角头像 → 个人信息 或 账户设置"
echo "4. 找到 'Group ID' 或 '组ID'"
echo "5. 复制Group ID"
echo ""
echo "=========================================="
echo ""
read -p "请输入你的MiniMax Group ID: " GROUP_ID

if [ -z "$GROUP_ID" ]; then
    echo "❌ Group ID不能为空"
    exit 1
fi

# 更新.env文件
ENV_FILE="/home/PRISM/PRISM/ProtocolPlanner/.env"

if grep -q "MINIMAX_GROUP_ID=your_minimax_group_id_here" "$ENV_FILE"; then
    # 替换占位符
    sed -i "s/MINIMAX_GROUP_ID=your_minimax_group_id_here/MINIMAX_GROUP_ID=$GROUP_ID/" "$ENV_FILE"
    echo ""
    echo "✅ Group ID已更新到 .env 文件"
else
    # 添加新行
    echo "MINIMAX_GROUP_ID=$GROUP_ID" >> "$ENV_FILE"
    echo ""
    echo "✅ Group ID已添加到 .env 文件"
fi

echo ""
echo "=========================================="
echo "验证配置"
echo "=========================================="
echo ""
grep MINIMAX "$ENV_FILE"

echo ""
echo "现在可以运行："
echo "  bash /home/PRISM/PRISM/run_stage1_safe.sh --experiment pcr --paradigm constrained --model minimax-m2"
