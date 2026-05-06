# 🔧 MiniMax API 错误解决方案

## ❌ 错误原因

```
your current token plan not support model, MiniMax-M1 (2061)
```

这不是技术问题，是**账户权限问题**：
1. ❌ `MINIMAX_GROUP_ID` 还是占位符：`your_minimax_group_id_here`
2. ❌ 你的MiniMax账户可能不支持M1模型

## ✅ 已修复：添加MiniMax-M2支持

我已经在 `run_stage1.py` 中添加了 `minimax-m2` 模型！

### 可用模型
```
Available models:
  minimax-text         minimax      MiniMax-Text-01
  minimax-m1           minimax      MiniMax-M1  ← 需要高级权限
  minimax-m2           minimax      MiniMax-M2  ← 新添加！
  glm-5                glm          glm-5
  glm-5-plus           glm          glm-5-plus
  glm-5-air            glm          glm-5-air
  glm-5-flash          glm          glm-5-flash
```

## 🚀 立即解决（2步）

### 第1步：获取Group ID

1. 打开 https://www.minimaxi.com/
2. 登录账户
3. 右上角头像 → **个人信息** 或 **账户设置**
4. 找到 **Group ID** 并复制

### 第2步：更新配置

**方法A: 运行配置脚本**
```bash
bash /home/PRISM/PRISM/SETUP_GROUP_ID.sh
```

**方法B: 手动编辑**
```bash
nano /home/PRISM/PRISM/ProtocolPlanner/.env
```

修改这一行：
```bash
# 修改前
MINIMAX_GROUP_ID=your_minimax_group_id_here

# 修改后（替换为你的真实Group ID）
MINIMAX_GROUP_ID=你的真实Group_ID
```

## 🎯 运行测试

```bash
# 使用MiniMax-M2（推荐）
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model minimax-m2 \
  --max-iterations 1

# 或使用MiniMax-Text-01（基础模型）
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model minimax-text \
  --max-iterations 1
```

## ❓ 常见问题

### Q: 为什么不是OpenAI兼容性问题？

**A**: 因为API确实连接成功了！错误信息来自MiniMax服务器，说明：
- ✅ 代理配置正确
- ✅ API Key有效
- ✅ 网络连接正常
- ❌ 只是账户权限不足

### Q: 如果我没有Group ID怎么办？

**A**:
1. 检查MiniMax控制台，有时不需要Group ID
2. 尝试使用 `minimax-text` 模型（权限要求更低）
3. 联系MiniMax客服确认账户权限

### Q: M1和M2有什么区别？

**A**:
- **MiniMax-M1**: 旧版本，可能需要特定权限
- **MiniMax-M2**: 新版本，可能更强大的模型
- **MiniMax-Text-01**: 基础文本模型，通常最容易访问

## 📝 检查当前配置

```bash
# 查看当前API配置
grep MINIMAX /home/PRISM/PRISM/ProtocolPlanner/.env

# 应该看到：
# MINIMAX_API_KEY=sk-cp-...
# MINIMAX_GROUP_ID=你的真实ID（不是your_minimax_group_id_here）
```

## 📞 需要帮助？

如果配置后仍然失败：
1. 确认Group ID是否正确
2. 检查MiniMax账户是否有余额
3. 尝试使用 `minimax-text` 模型
4. 联系MiniMax技术支持

---

**当前状态**:
- ✅ 已添加MiniMax-M2支持
- ⚠️ 需要提供真实的Group ID
- ✅ 可以尝试minimax-text或minimax-m2
