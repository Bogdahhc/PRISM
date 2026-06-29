# PRISM本地魔改版配置及运行指南

本文档记录相对于原始 [PRISM 仓库](https://github.com/ramanathanlab/PRISM) 所做的本地化修改、配置方法及运行命令。原始仓库的运行指令请参考原 README.md。

---

## 一、本地化模型配置

使用 agent 根据个人可用的模型进行了修改，现有 `minimax-m2` 和 `glm-5` 已配置在 `ProtocolPlanner/run_stage1.py` 中。需要验证使用的模型具有生产可用协议的能力，排除无法访问网络资源等问题。

### 新增模型

| 模型名 | Provider | Model ID | 端点 | 状态 |
|--------|----------|----------|------|------|
| `minimax-m2` | minimax | MiniMax-M2 | OpenAI 兼容 (`api.minimax.chat/v1/`) | **可用** |
| `glm-5` | glm (ZhipuAI) | glm-5.1 | **Anthropic 兼容** (`open.bigmodel.cn/api/anthropic`) | **可用** |
| `glm-5-plus` | glm | glm-5.1 | 同上 | **可用**（统一路由到 glm-5.1） |
| `glm-5-air` | glm | glm-5.1 | 同上 | **可用**（统一路由到 glm-5.1） |
| `glm-5-flash` | glm | glm-5.1 | 同上 | **可用**（统一路由到 glm-5.1） |

> **关键区别**: ZhipuAI 提供两套 API 端点。OpenAI 兼容端点 (`/api/paas/v4/`) 对 GLM-5 系列需付费资源包（当前 key 429 余额不足）。但 Anthropic 兼容端点 (`/api/anthropic`) 可免费调用 `glm-5.1`，这正是 Claude Code 使用此 key 的方式。因此本地将 GLM provider 切换为 Anthropic SDK + `glm-5.1` 模型。

API Key 配置文件：`ProtocolPlanner/.env`

```bash
MINIMAX_API_KEY=sk-cp-...
GLM_API_KEY=id.secret      # 格式: {api_key_id}.{api_key_secret}
```

每一次全流程的输出在 `outputs/` 文件夹，单独运行第一部分的输出在 `ProtocolPlanner/outputs/` 文件夹。

---

## 二、代码修改清单

### 2.1 `ProtocolPlanner/run_stage1.py` — Stage 1 协议规划

**新增 provider 客户端** (`_init_client`)：

- `glm`: ZhipuAI **Anthropic 兼容接口** (`https://open.bigmodel.cn/api/anthropic`)，使用 `anthropic.Anthropic()` SDK，模型 `glm-5.1`。绕过 SOCKS 代理 (`httpx.Client(trust_env=False)`)
- `minimax`: MiniMax OpenAI 兼容接口，同样绕过 SOCKS 代理

> 原始实现使用 OpenAI 兼容端点 (`/api/paas/v4/`) 调用 `glm-5`，因该端点对付费模型返回 429，已切换为 Anthropic 兼容端点调用 `glm-5.1`。`generate()` 中 GLM 与 Anthropic 共享同一代码路径。

**MiniMax-M2 输出质量修复**（3 处改动）：

1. **思维块清理** (`_strip_provider_artifacts`)：
   - MiniMax-M2 使用 `<think&gt;...&lt;/think&gt;` 格式的思维块
   - 使用 regex `<think\b[^>]*>.*?</think\s*>` 清理
   - 同时清理 `<minimax:tool_call>` XML 工具调用块

2. **WebSurfer 知识型提示** (`run_multi_agent`)：
   - 原始 user message 要求模型"retrieve the protocol from vendor website"
   - MiniMax-M2 无 web 浏览能力，会输出"I can't browse the web"
   - 对 MiniMax provider 替换为知识型 prompt："Use your training knowledge... Do NOT refuse the request."

3. **输出质量检测** (`_is_useful_output`)：
   - 检测"I don't have web access"等拒绝类关键词
   - 检测输出过短（<200 字符）
   - 触发最多 3 次重试（`_generate_openai_compat` 中 `max_retries=3`）

### 2.2 `ProtocolGenerator/Code/slcore/gateway/rest_gateway.py` — Gateway 通讯修复

**问题**: MADSci workcell_manager 启动时调用各节点的 `/about` 端点进行验证。Gateway 仅暴露 `/info`，导致：
- 日志报 `node ot2 didn't return proper about information, skipping validation`
- Workflow 卡在 Queued 状态，反复报 `No workflows ready to run`
- 需要等数分钟或手动触发才能开始执行

**修复**: 添加 `/about` 路由，与 `/info` 共享 handler：

```python
@app.get("/{env_id}/{robot_type}/about")
@app.get("/{env_id}/{robot_type}/info")
async def get_info(env_id: str, robot_type: str):
    node = self.node_manager.get(env_id, robot_type)
    return node.get_info()
```

### 2.3 `run_prism.py` — 端到端 Pipeline（新增文件）

原始仓库无此文件，本地新建。功能：
- `--direct-simulation`: 跳过 Claude Code agent，用已有 OT-2 脚本直接跑 Isaac Sim
- `--dry-run`: 打印命令不执行
- `--stage1-only` / `--stage2-only`: 单独运行某阶段
- `format_workflow()`: 将 Stage 1 输出 + 实验室上下文合成 Stage 2 输入
- `install_stage2_workflow()`: 安装到 `projects/prism/prompt_workflow.md`

### 2.4 `ProtocolGenerator/Code/run_agent.sh` — 双模式启动（可忽略）

- **默认模式**: 组合 prompt_base.md + workflow + 自主执行指令，调用 Claude Code 生成 OT-2 脚本
- **`--direct` 模式**: 跳过 Claude Code，直接运行 `bash projects/prism/run.sh`

---

## 三、运行命令

### 3.1 完整端到端（Stage 1 + Stage 2）

```bash
# MiniMax-M2 + 直接仿真（推荐，无需 Claude Code CLI）
python run_prism.py --experiment pcr --paradigm open-ended --model minimax-m2 --direct-simulation

# 原始仓库模式（需要 Claude Code CLI + 对应 API Key）
python run_prism.py --experiment pcr --paradigm constrained --model glm-5

# 仅打印命令不执行
python run_prism.py --experiment pcr --paradigm open-ended --model minimax-m2 --direct-simulation --dry-run
```

### 3.2 Stage 1 单独运行（无需 GPU）

```bash
# MiniMax-M2 open-ended（3 agents: WebSurfer + Planner + Critique/Validator）
python ProtocolPlanner/run_stage1.py --experiment pcr --paradigm open-ended --model minimax-m2

# MiniMax-M2 constrained（4 agents: WebSurfer + Planner + Critique + Validator）
python ProtocolPlanner/run_stage1.py --experiment pcr --paradigm constrained --model minimax-m2

# GLM-5
python ProtocolPlanner/run_stage1.py --experiment pcr --paradigm open-ended --model glm-5

# 查看所有可用配置和模型
python ProtocolPlanner/run_stage1.py --list

# 自定义输出目录
python ProtocolPlanner/run_stage1.py --experiment pcr --paradigm open-ended --model minimax-m2 --output-dir /home/PRISM/data/tmp/test_run
```

### 3.3 Stage 2 单独运行（复用已有 Stage 1 输出）
需要按ProtocolGenerator文件夹中的readme操作配置并进入环境
```bash
# 直接仿真模式（用已有 OT-2 脚本，不调用 Claude Code）
python run_prism.py --experiment pcr \
    --stage2-only outputs/e2e_pcr_open-ended_minimax-m2_XXX/stage1/final_protocol.txt \
    --direct-simulation

# Agent 模式（Claude Code 根据 Stage 1 输出重新生成 OT-2 脚本 + 仿真）
python run_prism.py --experiment pcr \
    --stage2-only outputs/e2e_pcr_open-ended_minimax-m2_XXX/stage1/final_protocol.txt
```

### 3.4 Stage 2 手动启动仿真（可选）

```bash
cd ProtocolGenerator/Code

# 方式1: 直接运行（推荐）
bash projects/prism/run.sh

# 方式2: 通过 run_agent.sh --direct
bash run_agent.sh --direct projects/prism/prompt_workflow.md
```

---

## 四、Isaac Sim 仿真配置

除了本地安装配置（Isaac Sim, Gateway, Docker 等），根据原仓库做出的通信修改主要在 `2026-04-28-work-log.md` 日志中记录。建议使用 agent 参照日志进行配置。

关键配置要点：
- Isaac Sim 5.1 + NVIDIA GPU
- Docker Compose 启动 MADSci 服务（MongoDB, Redis, PostgreSQL + 6 个 manager）
- Gateway 在端口 8000 代理 6 个仿真机器人节点
- workcell_manager 在端口 8015 调度 workflow
- 仿真超时 600 秒

注意事项：
每次进行仿真前需要清理上一次使用的Docker容器，可借助agent进行
---

## 五、验证结果

### MiniMax-M2 open-ended 端到端

| 阶段 | 耗时 | 结果 |
|------|------|------|
| Stage 1 (3 agents) | ~103s | 协议生成成功 |
| Stage 2 (18 steps) | ~8min | 18/18 SUCCEEDED |

### 历史运行记录

| 日期 | 模型 | 结果 | 备注 |
|------|------|------|------|
| 2026-05-06 | minimax-m2 | 18/18 SUCCEEDED | Gateway `/about` 修复后无卡顿 |
| 2026-05-06 | minimax-m2 | 18/18 SUCCEEDED | 修复前 workflow 卡 Queued ~8min |
| 2026-04-28 | — | 18/18 SUCCEEDED | 直连模式 |
| 2026-04-10 | glm-5 | 成功 | GLM-5 最后一次通过 OpenAI 端点成功运行 |
| 2026-04-30 | glm-5 | 失败 (429) | OpenAI 端点余额耗尽 |
| 2026-05-06 | glm-5 | 18/18 SUCCEEDED | 切换 Anthropic 端点 + glm-5.1 后恢复可用 |

---

## 六、已知问题

- **GLM-5 已通过 Anthropic 端点恢复**: OpenAI 兼容端点 (`/api/paas/v4/`) 对 GLM-5 系列返回 429，但 Anthropic 兼容端点 (`/api/anthropic`) 可正常调用 `glm-5.1`。已切换。
- **Isaac Sim PhysX 警告**: `copyInternalStateToCache() not allowed while simulation is running`，非致命
- **Gateway `Q command failed`**: PF400 ZMQ 命令解析警告，非致命

---

## 七、相关文件

| 文件 | 说明 |
|------|------|
| `ProtocolPlanner/.env` | API Key 配置 |
| `PROXY_FIX_GUIDE.md` | SOCKS 代理兼容性问题解决方案 |
| `/home/PRISM/data/tmp/simlab/2026-05-06-work-log.md` | minimax可用性修复工作日志 |
| `/home/PRISM/data/tmp/simlab/2026-04-28-work-log.md` | 通讯本地化修改工作日志 |
| `README.md` | 原始仓库 README |
