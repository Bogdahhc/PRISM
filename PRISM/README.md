# PRISM 本地化分支

PRISM（Protocol Refinement through Intelligent Simulation Modeling）是一个面向机器人实验室的自动化实验协议生成、仿真验证和执行框架。本地化分支在原始 PRISM 仓库基础上，补齐了 Stage 1 到 Stage 2 的端到端入口，并适配了本地可用的大模型、Isaac Sim 5.1、MADSci 服务和仿真通信链路。

本 README 汇总现有 Markdown 文档中的最新可用信息。更细的安装日志、模型问题和故障排查见文末的“相关文档”。

## 当前状态

- Stage 1 协议规划已本地化，支持 PCR 与 Cell Painting 的 multi-agent / single-agent prompt 配置。
- 已接入本地可用模型路由：`glm-5` 系列走智谱 Anthropic 兼容端点，`minimax-m2` 走 MiniMax OpenAI 兼容端点。
- 新增 `run_prism.py`，可串联 Stage 1 协议规划和 Stage 2 仿真验证。
- Stage 2 使用 Isaac Sim + MADSci + REST Gateway + ZMQ 机器人节点模拟完整实验室执行。
- Gateway 已补 `/about` 路由，修复 MADSci workcell manager 校验节点信息后 workflow 长时间 Queued 的问题。
- `run_agent.sh --direct` 支持跳过 Claude Code，直接运行现有 PRISM 仿真工程，适合验证 Isaac Sim/MADSci 链路。

## 工作流

PRISM 本地化流水线分为两个阶段：

1. **Stage 1: Protocol Planning**
   - 输入实验类型、prompt 范式和模型。
   - 多代理或单代理 LLM 生成结构化实验步骤。
   - 输出 `final_protocol.txt`。

2. **Stage 2: Protocol Generation + Simulation Validation**
   - 将 Stage 1 的抽象协议补充实验室上下文、deck 位置和后处理步骤。
   - 生成或复用 OT-2 脚本和 workflow YAML。
   - 在 Isaac Sim 数字孪生中通过 MADSci 执行。
   - 根据仿真错误迭代修正，直到 workflow 可执行。

```text
user request
  -> ProtocolPlanner/run_stage1.py
  -> final_protocol.txt
  -> run_prism.py format_workflow()
  -> ProtocolGenerator/Code/projects/prism/prompt_workflow.md
  -> run_agent.sh
  -> Isaac Sim + MADSci simulation
```

## 仓库结构

```text
PRISM/
├── run_prism.py
├── setup_env.sh
├── check_dependencies.sh
├── ProtocolPlanner/
│   ├── run_stage1.py
│   ├── requirements.txt
│   ├── .env.example
│   └── Prompts/
│       ├── PCR/
│       └── CellPainting/
├── ProtocolGenerator/
│   ├── Prompts/
│   └── Code/
│       ├── run_agent.sh
│       ├── setup-isaacsim.sh
│       ├── setup-madsci.sh
│       ├── activate-isaacsim.sh
│       ├── activate-madsci.sh
│       ├── slcore/
│       ├── assets/
│       ├── tools/
│       ├── forks/
│       └── projects/prism/
│           ├── prompt_base.md
│           ├── prompt_workflow.md
│           ├── run.sh
│           ├── run_sim.py
│           ├── run_workflow.py
│           └── madsci/
├── outputs/
└── *.md
```

## 环境要求

### Stage 1

- Python 3.10+
- `ProtocolPlanner/requirements.txt`
- 至少一个可用模型 API key

```bash
cd /home/PRISM/PRISM
pip install -r ProtocolPlanner/requirements.txt
```

### Stage 2

- Ubuntu/Linux
- NVIDIA GPU 和可运行 Isaac Sim 5.1 的驱动
- Python 3.11：Isaac Sim 环境
- Python 3.12：MADSci 环境
- Docker 与 Docker Compose
- 可选：Claude Code CLI（仅 agent 模式需要）

`ProtocolGenerator/Code/README.md` 是 Stage 2 的详细说明。

## 配置

复制示例环境文件并填写自己的 key。不要提交真实 key。

```bash
cd /home/PRISM/PRISM
cp ProtocolPlanner/.env.example ProtocolPlanner/.env
```

常用字段：

```bash
GLM_API_KEY=your_glm_key
MINIMAX_API_KEY=your_minimax_key
MINIMAX_GROUP_ID=your_minimax_group_id
OPENAI_API_KEY=optional_openai_key
ANTHROPIC_API_KEY=optional_anthropic_key
GOOGLE_API_KEY=optional_google_key
```

当前本地文档推荐优先验证：

- `glm-5`：走 `https://open.bigmodel.cn/api/anthropic`，实际模型路由为 `glm-5.1`。
- `minimax-m2`：走 `https://api.minimax.chat/v1/`。

如果遇到代理导致 API SDK 连接异常，参考 `PROXY_FIX_GUIDE.md` 和 `SOCKS_PROXY_FIX.md`。本地代码对 GLM/MiniMax 客户端已使用 `httpx.Client(trust_env=False)` 绕过 SOCKS 环境变量。

## 快速开始

### 1. 查看 Stage 1 可用配置

```bash
cd /home/PRISM/PRISM/ProtocolPlanner
python run_stage1.py --list
```

### 2. 只运行 Stage 1

```bash
cd /home/PRISM/PRISM
python run_prism.py \
  --experiment pcr \
  --paradigm open-ended \
  --model minimax-m2 \
  --stage1-only
```

也可以直接调用：

```bash
cd /home/PRISM/PRISM/ProtocolPlanner
python run_stage1.py \
  --experiment pcr \
  --paradigm constrained \
  --model glm-5 \
  --mode multi-agent \
  --max-iterations 3
```

### 3. 端到端 dry run

只打印 Stage 1/Stage 2 将执行的命令，不调用模型、不启动 Isaac Sim：

```bash
cd /home/PRISM/PRISM
python run_prism.py \
  --experiment pcr \
  --paradigm open-ended \
  --model minimax-m2 \
  --direct-simulation \
  --dry-run
```

### 4. 端到端运行：Stage 1 + 直接仿真

推荐先用 direct simulation 验证 Stage 1 到 Stage 2 的文件交接和仿真链路。该模式跳过 Claude Code，不重新生成 OT-2/workflow 文件。

```bash
cd /home/PRISM/PRISM
python run_prism.py \
  --experiment pcr \
  --paradigm open-ended \
  --model minimax-m2 \
  --direct-simulation
```

### 5. Stage 2 only：复用已有 Stage 1 输出

```bash
cd /home/PRISM/PRISM
python run_prism.py \
  --experiment pcr \
  --stage2-only outputs/e2e_pcr_open-ended_minimax-m2_YYYYMMDD_HHMMSS/stage1/final_protocol.txt \
  --direct-simulation
```

### 6. 手动运行 Stage 2 仿真

```bash
cd /home/PRISM/PRISM/ProtocolGenerator/Code
bash projects/prism/run.sh
```

或通过双模式入口：

```bash
cd /home/PRISM/PRISM/ProtocolGenerator/Code
bash run_agent.sh --direct projects/prism/prompt_workflow.md
```

## Stage 1 说明

`ProtocolPlanner/run_stage1.py` 管理 prompt 配置、模型路由和多代理迭代。

主要实验配置：

| Experiment | Paradigm | Mode | Agents |
| --- | --- | --- | --- |
| `pcr` | `constrained` | `multi-agent` | websurfer, planner, critique, validator |
| `pcr` | `constrained-detailed` | `multi-agent` | websurfer, planner, critique, validator |
| `pcr` | `open-ended` | `multi-agent` | websurfer, planner, critique_validator |
| `pcr` | `fixed` | `single-agent` | single |
| `pcr` | `not-set` | `single-agent` | single |
| `pcr` | `open-ended` | `single-agent` | single |
| `cellpainting` | `multi_agent` | `multi-agent` | websurfer, planner, critique, validator |
| `cellpainting` | `single` | `single-agent` | single |

本地化改动：

- GLM provider 改为智谱 Anthropic 兼容端点。
- MiniMax provider 使用 OpenAI 兼容端点。
- MiniMax 输出会清理 `<think>...</think>` 与工具调用 XML。
- 对“不能浏览网页”的拒绝类输出做质量检测和重试。
- MiniMax WebSurfer prompt 改成知识型检索提示，避免模型因无浏览器能力直接拒答。

## Stage 2 说明

`ProtocolGenerator/Code` 集成 Isaac Sim 和 MADSci，用于执行 PCR 自动化实验的数字孪生验证。

核心组件：

- `slcore/`：仿真核心库、REST Gateway、机器人节点和 ZMQ 通信。
- `projects/prism/`：PCR workflow、prompt、MADSci 配置和仿真启动脚本。
- `tools/wei_2_yaml.py`：旧 WEI workflow 到 MADSci YAML 的转换工具。
- `forks/`：Opentrons 等第三方库补丁，使硬件控制命令转发到 Isaac Sim。
- `assets/`：机器人、labware 和场景资产。

通信链路：

```text
MADSci Workcell Manager
  -> REST Gateway :8000
  -> ZMQ DEALER/ROUTER
  -> Isaac Sim robot servers
```

PRISM 项目默认包含 6 类仪器：

| Instrument | Role |
| --- | --- |
| OT-2 | 液体处理 |
| PF400 | 板转运 |
| Sealer | 封膜 |
| Thermocycler | PCR 循环 |
| Peeler | 揭膜 |
| Hidex | 酶标/读板 |

## 安装与验证

### 通用环境变量

```bash
cd /home/PRISM/PRISM
source setup_env.sh
bash check_dependencies.sh
```

### MADSci

```bash
cd /home/PRISM/PRISM/ProtocolGenerator/Code
./setup-madsci.sh
source activate-madsci.sh
python -c "import madsci; import opentrons; print('MADSci OK')"
```

### Isaac Sim

自动安装：

```bash
cd /home/PRISM/PRISM/ProtocolGenerator/Code
./setup-isaacsim.sh
```

如果 NVIDIA wheel 校验或缓存下载失败，可参考 `ISAAC_SIM_INSTALL.md`、`INSTALL_PROGRESS.md` 和手动脚本：

```bash
cd /home/PRISM/PRISM
bash install-isaacsim-manual.sh
```

或在 `ProtocolGenerator/Code` 下手动创建 Python 3.11 环境：

```bash
python3.11 -m venv .venv-isaacsim
source .venv-isaacsim/bin/activate
pip install --upgrade pip
pip install --extra-index-url https://pypi.nvidia.com/ "isaacsim[all,extscache]==5.1.0"
pip install -r requirements-isaacsim.in
python -c "import isaacsim; print('Isaac Sim OK')"
```

## 输出目录

- Stage 1 单独运行：`ProtocolPlanner/outputs/`
- 端到端运行：`outputs/e2e_<experiment>_<paradigm>_<model>_<timestamp>/`
- Stage 2 仿真日志：`/tmp/simlab/<timestamp>/`

典型端到端输出结构：

```text
outputs/e2e_pcr_open-ended_minimax-m2_YYYYMMDD_HHMMSS/
├── stage1/
│   └── final_protocol.txt
└── stage2_workflow.md
```

## 已验证结果

根据现有工作日志，关键验证包括：

- MiniMax-M2 open-ended Stage 1 可生成 PCR 协议。
- Gateway `/about` 修复后，MADSci workflow 不再因节点 about 校验缺失长时间 Queued。
- 直接仿真模式下 PCR workflow 曾达到 18/18 steps `SUCCEEDED`。
- GLM-5 已从余额受限的 OpenAI 兼容端点切换到 Anthropic 兼容端点调用 `glm-5.1`。

## 常见问题

### GLM 返回 429 或余额不足

历史文档中记录过智谱 OpenAI 兼容端点余额不足问题。本地代码已切到 Anthropic 兼容端点，但仍需要有效 `GLM_API_KEY` 和可用额度。见 `GLM5_BALANCE_ISSUE.md`。

### MiniMax 报模型权限或 Group ID 错误

确认 `.env` 中同时设置：

```bash
MINIMAX_API_KEY=your_key
MINIMAX_GROUP_ID=your_group_id
```

如模型权限不足，先确认账号套餐是否支持目标模型。见 `MINIMAX_ERROR_FIX.md` 和 `MINIMAX_GROUP_ID_GUIDE.md`。

### Isaac Sim wheel SHA256 或下载失败

清理 pip/uv 缓存后重试，或使用手动安装脚本：

```bash
rm -rf ~/.cache/pip ~/.cache/uv
bash /home/PRISM/PRISM/install-isaacsim-manual.sh
```

### Workflow 卡在 Queued

先确认 REST Gateway 暴露 `/about` 和 `/info`，并检查 MADSci workcell manager 日志。当前本地代码已在 `rest_gateway.py` 添加 `/about` 路由。

### 每次仿真前 Docker 状态不干净

仿真前建议确认旧容器、端口和 `/tmp/simlab` 运行态不会干扰本次执行。清理时先确认目标容器/进程，再停止，避免误杀无关任务。

## 相关文档

| 文档 | 内容 |
| --- | --- |
| `PRISM本地魔改版配置及运行指南.md` | 本地化改动、推荐命令和历史验证结果 |
| `ProtocolGenerator/Code/README.md` | Stage 2 Isaac Sim + MADSci 详细说明 |
| `QUICK_START.md` | 早期快速开始和安装清单 |
| `CONFIG_STATUS.md` / `STATUS.md` | 早期配置状态记录 |
| `ISAAC_SIM_INSTALL.md` / `INSTALL_PROGRESS.md` | Isaac Sim 安装问题和进度记录 |
| `STAGE1_UPDATE_REPORT.md` | Stage 1 模型配置更新记录 |
| `GLM5_BALANCE_ISSUE.md` | GLM API 余额和端点问题记录 |
| `MINIMAX_ERROR_FIX.md` / `MINIMAX_GROUP_ID_GUIDE.md` | MiniMax 权限、Group ID 和排错记录 |
| `PROXY_FIX_GUIDE.md` / `SOCKS_PROXY_FIX.md` | 代理兼容性问题 |
| `2026-04-24-work-log.md` / `2026-05-06-work-log.md` | 本地运行和修复日志 |

## Citation

If you use PRISM or build upon this work, please cite the original PRISM work:

```bibtex
@article{prism2025,
  title={PRISM: Protocol Refinement through Intelligent Simulation Modeling},
  author={...},
  journal={...},
  year={2025}
}
```

## Scope

This repository is for research and benchmarking. Generated protocols must be independently reviewed before use in safety-critical or production laboratory environments.
