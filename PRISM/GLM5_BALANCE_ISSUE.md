# GLM-5 API 配置检查报告

**检查时间**: 2026-04-02 12:30
**状态**: ❌ 账户余额不足

## ✅ 配置检查结果

### 1. API Key配置 - **正确**
```
GLM_API_KEY: 35787d8f2d38448d9959...tLBW1dL6te1Bmcy3
```
✅ 格式正确（包含点分隔符）
✅ 已加载到环境变量
✅ 长度符合智谱API Key格式

### 2. API连接 - **成功**
✅ 网络连接正常
✅ 成功连接到智谱服务器
✅ 服务器识别了API Key

### 3. 错误信息 - **账户余额不足**

**错误详情**:
```json
{
  "error": {
    "code": "1113",
    "message": "余额不足或无可用资源包,请充值。"
  }
}
```

**错误代码**: `429` (HTTP Too Many Requests)
**错误原因**: 账户余额不足

## ❌ 问题原因

**不是配置问题**，- ❌ API Key 有效
- ❌ 网络连接正常
- ❌ API端点正确 (`https://open.bigmodel.cn/api/paas/v4`)

**是账户余额问题**：
- ✅ 你的GLM账户余额为0或不足
- ✅ 没有可用的资源包

## 🚀 解决方案

### 方案1: 充值GLM账户（推荐）

1. **登录智谱AI开放平台**
   - 访问: https://open.bigmodel.cn/
   - 登录你的账户

2. **查看账户余额**
   - 进入"账户中心" → "余额管理"
   - 查看当前余额

3. **充值**
   - 选择充值金额
   - 完成支付

4. **验证充值**
   ```bash
   bash /home/PRISM/PRISM/run_stage1_safe.sh \
     --experiment pcr \
     --paradigm constrained \
     --model glm-5 \
     --max-iterations 1
   ```

### 方案2: 使用免费额度

智谱AI通常为新用户提供免费额度：

1. **检查免费额度**
   - 登录 https://open.bigmodel.cn/
   - 查看"新手福利"或"免费额度"

2. **领取免费额度**（如果有）

3. **等待额度生效**（通常立即生效）

### 方案3: 申请测试额度

1. 联系智谱AI客服
2. 说明是研究用途
3. 申请测试额度

### 方案4: 临时使用其他模型

如果需要立即测试流程，可以：

**获取MiniMax Group ID**:
```bash
# 1. 访问 https://www.minimaxi.com/
# 2. 获取Group ID
# 3. 更新配置
nano /home/PRISM/PRISM/ProtocolPlanner/.env
# 修改: MINIMAX_GROUP_ID=你的真实ID
```

**使用MiniMax**:
```bash
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model minimax-text \
  --max-iterations 1
```

## 📊 测试结果

| 测试项 | 状态 | 说明 |
|-------|------|------|
| API Key格式 | ✅ | 格式正确 |
| 网络连接 | ✅ | 连接成功 |
| 服务器认证 | ✅ | Key被识别 |
| 账户余额 | ❌ | **余额不足** |
| 模型访问 | ❌ | 需要充值 |

## 💡 推荐行动

**立即行动**:
1. 🔥 **充值GLM账户** - 最快的解决方案
2. 或 📧 联系智谱AI客服申请测试额度

**充值后验证**:
```bash
# 测试GLM-5
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model glm-5 \
  --max-iterations 1
```

## 📞 智谱AI联系方式

- **官网**: https://open.bigmodel.cn/
- **客服**: 在官网右侧有在线客服
- **文档**: https://open.bigmodel.cn/dev/api

## 🎯 预期充值金额

根据协议规划任务的复杂度：
- **最低**: 10-20元（足够测试）
- **推荐**: 50-100元（可运行多次实验）

---

**总结**: Stage 1配置完全正确，只是GLM账户余额不足。请充值后重试。
