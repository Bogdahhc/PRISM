# MiniMax API 错误解决方案

## 🔍 问题分析

**错误信息**:
```
openai.InternalServerError: Error code: 500
{'type': 'error', 'error': {'type': 'server_error', 
 'message': 'your current token plan not support model, MiniMax-M1 (2061)'}}
```

### 问题原因

❌ **不是代理问题** - API连接成功  
❌ **不是OpenAI兼容性问题** - MiniMax确实提供OpenAI兼容接口  
✅ **是你的MiniMax账户权限问题**

**具体原因**:
1. 你的MiniMax API密钥没有使用`MiniMax-M1`模型的权限
2. `MINIMAX_GROUP_ID` 还是占位符 `your_minimax_group_id_here`
3. MiniMax的某些模型需要特定的套餐或权限

## ✅ 解决方案

### 方案1: 提供真实的Group ID（推荐）

**第一步**: 获取你的MiniMax Group ID

1. 登录 [MiniMax控制台](https://www.minimaxi.com/)
2. 进入"个人信息"或"项目设置"
3. 找到你的Group ID

**第二步**: 更新.env文件

```bash
nano /home/PRISM/PRISM/ProtocolPlanner/.env
```

修改为：
```bash
MINIMAX_API_KEY=sk-cp-eqbPLimc1Dz3eUIPWOAypaRr11ZngN6xM-m_u_7ahb0HdEIVIuMwzua7LR_IeAnak8YuCpFIf4OMIaVEl3Ve2NRmE1w1rk_8D2XB3bCZLt_0YNv5GoXuj1E
MINIMAX_GROUP_ID=你的真实Group_ID  # ← 修改这里
```

**第三步**: 重新运行

```bash
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model minimax-m1
```

### 方案2: 使用MiniMax-Text-01模型

如果M1模型不可用，可以尝试其他MiniMax模型：

```bash
# 使用MiniMax-Text-01（通常更容易访问）
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model minimax-text
```

### 方案3: 使用GLM-5模型（已知可用）

如果MiniMax账户权限有限，继续使用GLM-5：

```bash
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model glm-5
```

**注意**: GLM-5也需要余额，你之前遇到了余额不足的错误。

### 方案4: 升级MiniMax账户

1. 登录MiniMax控制台
2. 查看可用的模型和套餐
3. 升级到支持MiniMax-M1的套餐
4. 或购买资源包

## 📊 MiniMax模型对比

| 模型 | Model ID | 权限要求 | 推荐度 |
|------|----------|----------|--------|
| minimax-text | MiniMax-Text-01 | 基础套餐 | ⭐⭐⭐ |
| minimax-m1 | MiniMax-M1 | 高级套餐 | ⭐⭐⭐⭐⭐ |

## 🔍 验证API配置

### 测试MiniMax API连接

创建测试脚本：

```bash
cat > /tmp/test_minimax.py << 'EOF'
import os
import sys
sys.path.insert(0, '/home/PRISM/PRISM/ProtocolPlanner')

# 加载.env
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path('/home/PRISM/PRISM/ProtocolPlanner/.env'))

from openai import OpenAI

api_key = os.getenv('MINIMAX_API_KEY')
group_id = os.getenv('MINIMAX_GROUP_ID')

print("=" * 60)
print("MiniMax API 配置检查")
print("=" * 60)
print(f"API Key: {api_key[:20]}...{api_key[-10:]}")
print(f"Group ID: {group_id}")
print()

# 测试连接
client = OpenAI(api_key=api_key, base_url="https://api.minimax.chat/v1")

print("测试模型: MiniMax-Text-01")
try:
    response = client.chat.completions.create(
        model="MiniMax-Text-01",
        messages=[{"role": "user", "content": "你好"}],
        max_tokens=10
    )
    print("✅ MiniMax-Text-01 可用")
    print(f"响应: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ MiniMax-Text-01 失败: {e}")

print()
print("测试模型: MiniMax-M1")
try:
    response = client.chat.completions.create(
        model="MiniMax-M1",
        messages=[{"role": "user", "content": "你好"}],
        max_tokens=10
    )
    print("✅ MiniMax-M1 可用")
    print(f"响应: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ MiniMax-M1 失败: {e}")
EOF

unset ALL_PROXY all_proxy
python /tmp/test_minimax.py
```

## 📝 当前配置状态

```bash
# 查看当前配置
cat /home/PRISM/PRISM/ProtocolPlanner/.env | grep -i minimax
```

**当前配置**:
- ✅ `MINIMAX_API_KEY`: 已配置
- ⚠️ `MINIMAX_GROUP_ID`: **仍然是占位符** ← 需要修改

## 🚀 推荐步骤

1. **立即做**:
   ```bash
   # 获取你的Group ID并更新.env
   nano /home/PRISM/PRISM/ProtocolPlanner/.env
   ```

2. **测试可用模型**:
   ```bash
   # 先测试MiniMax-Text-01
   bash /home/PRISM/PRISM/run_stage1_safe.sh \
     --experiment pcr \
     --paradigm constrained \
     --model minimax-text \
     --max-iterations 1
   ```

3. **如果还是失败**:
   - 联系MiniMax客服确认账户权限
   - 或暂时使用GLM-5（需要充值）

## 💡 关于OpenAI兼容性

**你的疑问**: "是否是因为openai端口无法接入minimax的api"

**答案**: ❌ 不是这个问题

**证据**:
1. ✅ API成功连接到MiniMax服务器
2. ✅ 收到了服务器响应（虽然是错误）
3. ✅ MiniMax确实提供OpenAI兼容接口
4. ✅ base_url配置正确: `https://api.minimax.chat/v1`

**真正的问题**: MiniMax账户权限，而不是技术兼容性问题。

## 📞 需要帮助？

如果你不确定你的MiniMax Group ID或账户权限：
1. 登录 https://www.minimaxi.com/
2. 查看账户设置和可用模型
3. 联系MiniMax技术支持

---

**总结**: API连接正常，问题是账户权限。请提供真实的Group ID或尝试MiniMax-Text-01模型。
