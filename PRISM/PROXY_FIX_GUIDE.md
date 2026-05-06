# PRISM 代理配置问题解决方案

## 问题描述

运行Stage 1时遇到错误：
```
ValueError: Unknown scheme for proxy URL URL('socks://127.0.0.1:7897/')
```

## 问题原因

Python的 httpx 库（被 openai 库使用）**不支持 SOCKS 代理协议**。

你的环境变量中同时设置了：
- HTTP代理: `http_proxy=http://127.0.0.1:7897` （✅ 兼容）
- SOCKS代理: `ALL_PROXY=socks://127.0.0.1:7897/` （❌ 不兼容）

httpx 库会优先尝试使用 `ALL_PROXY`，但遇到不支持的 `socks://` 协议就报错了。

## 解决方案

### 方案1: 临时禁用 SOCKS 代理（推荐）

**运行Stage 1时临时禁用ALL_PROXY**:
```bash
cd /home/PRISM/PRISM/ProtocolPlanner

# 临时禁用SOCKS代理，保留HTTP代理
unset ALL_PROXY all_proxy

# 运行脚本
python run_stage1.py --experiment pcr --paradigm constrained --model glm-5
```

### 方案2: 创建启动脚本

创建 `/home/PRISM/PRISM/run_stage1_no_socks.sh`:
```bash
#!/bin/bash
# 运行Stage 1并自动处理代理问题

cd /home/PRISM/PRISM/ProtocolPlanner

# 临时禁用SOCKS代理
OLD_ALL_PROXY=$ALL_PROXY
OLD_all_proxy=$all_proxy
unset ALL_PROXY all_proxy

# 运行命令
python run_stage1.py "$@"

# 恢复代理设置
export ALL_PROXY=$OLD_ALL_PROXY
export all_proxy=$OLD_all_proxy
```

**使用方法**:
```bash
chmod +x /home/PRISM/PRISM/run_stage1_no_socks.sh

# 使用脚本运行
bash /home/PRISM/PRISM/run_stage1_no_socks.sh --experiment pcr --paradigm constrained --model glm-5
```

### 方案3: 修改 .bashrc 只使用 HTTP 代理

编辑 `~/.bashrc`，找到代理设置部分，修改为：
```bash
# 只使用HTTP代理，不使用SOCKS
export http_proxy="http://127.0.0.1:7897"
export https_proxy="http://127.0.0.1:7897"
# 不要设置 ALL_PROXY 或 all_proxy
# export ALL_PROXY="socks://127.0.0.1:7897/"  # 注释掉这一行
# export all_proxy="socks://127.0.0.1:7897/"  # 注释掉这一行
```

然后重新加载:
```bash
source ~/.bashrc
```

### 方案4: 安装 SOCKS 支持（高级）

如果确实需要使用SOCKS代理，可以安装额外的包：
```bash
pip install httpx[socks]
```

但这可能会引入额外的依赖，不建议。

## 推荐方案

**最简单的方法**：使用方案1，在运行Stage 1时临时禁用SOCKS代理。

创建一个别名方便使用：
```bash
echo 'alias run_prism_stage1="cd /home/PRISM/PRISM/ProtocolPlanner && unset ALL_PROXY all_proxy && python run_stage1.py"' >> ~/.bashrc
source ~/.bashrc

# 使用别名
run_prism_stage1 --experiment pcr --paradigm constrained --model glm-5
```

## 为什么HTTP代理能用但SOCKS不能用？

- **HTTP代理**: httpx 原生支持，直接转发HTTP请求
- **SOCKS代理**: 需要额外的库支持（如 PySocks），httpx 默认不包含

你的代理软件（可能是Clash或类似工具）同时提供了两种代理方式：
- HTTP代理端口: 7897
- SOCKS代理端口: 7897

两者功能相同，但Python库对HTTP代理的支持更好。

## 验证修复

```bash
# 1. 检查当前代理设置
env | grep -i proxy

# 2. 临时禁用SOCKS代理
unset ALL_PROXY all_proxy

# 3. 验证Stage 1可以运行
cd /home/PRISM/PRISM/ProtocolPlanner
python run_stage1.py --list

# 4. 运行测试
python run_stage1.py --experiment pcr --paradigm constrained --model glm-5 --mode multi-agent --max-iterations 1
```

## 总结

- ❌ 问题: httpx 不支持 `socks://` 代理
- ✅ 解决: 禁用 `ALL_PROXY`，只使用 `http_proxy` 和 `https_proxy`
- 💡 建议: 创建启动脚本自动处理代理问题
