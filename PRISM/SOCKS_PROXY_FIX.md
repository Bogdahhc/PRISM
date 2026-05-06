# SOCKS 代理问题解决方案

## 问题原因

你的代理设置中有 `ALL_PROXY=socks://127.0.0.1:7897/`，但 Python 的 httpx 库（被 openai 库使用）**不支持 SOCKS 代理协议**，只支持 HTTP/HTTPS 代理。

## 为什么代理地址无法运行

1. **httpx 库的限制**: Python的httpx库不支持 `socks://` 协议
2. **环境变量冲突**: 你同时设置了HTTP代理和SOCKS代理，httpx会尝试使用SOCKS代理，导致报错
3. **openai 库依赖**: Stage 1使用openai库调用GLM/MiniMax API，openai库底层使用httpx

## 解决方案

### 方案1: 使用安全启动脚本（推荐）✅

我已经为你创建了一个安全启动脚本，它会自动处理代理问题：

```bash
# 列出配置
bash /home/PRISM/PRISM/run_stage1_safe.sh --list

# 运行协议规划
bash /home/PRISM/PRISM/run_stage1_safe.sh \
  --experiment pcr \
  --paradigm constrained \
  --model glm-5 \
  --mode multi-agent \
  --max-iterations 3
```

**脚本功能**:
- ✅ 自动检测并禁用SOCKS代理
- ✅ 保留HTTP代理（http://127.0.0.1:7897）
- ✅ 运行完成后恢复原始设置
- ✅ 适用于所有run_stage1.py参数

### 方案2: 手动禁用SOCKS代理

```bash
cd /home/PRISM/PRISM/ProtocolPlanner

# 临时禁用SOCKS代理
unset ALL_PROXY all_proxy

# 运行脚本（HTTP代理仍然有效）
python run_stage1.py --experiment pcr --paradigm constrained --model glm-5
```

### 方案3: 修改 ~/.bashrc 永久修复

编辑 `~/.bashrc`，删除或注释掉SOCKS代理设置：

```bash
# 编辑bashrc
nano ~/.bashrc

# 找到类似以下的行并注释掉：
# export ALL_PROXY="socks://127.0.0.1:7897/"
# export all_proxy="socks://127.0.0.1:7897/"

# 保留HTTP代理：
export http_proxy="http://127.0.0.1:7897"
export https_proxy="http://127.0.0.1:7897"

# 保存后重新加载
source ~/.bashrc
```

### 方案4: 安装SOCKS支持（高级）

如果你必须使用SOCKS代理，可以安装支持库：

```bash
# 安装httpx的SOCKS支持
pip install 'httpx[socks]'

# 或安装 socksio
pip install socksio
```

## 验证修复

运行以下命令验证问题已解决：

```bash
# 使用安全脚本
bash /home/PRISM/PRISM/run_stage1_safe.sh --list

# 应该看到正常的配置输出，没有代理错误
```

## 代理配置最佳实践

推荐只使用HTTP代理，不使用SOCKS代理：

```bash
# ~/.bashrc 中的推荐配置
export http_proxy="http://127.0.0.1:7897"
export https_proxy="http://127.0.0.1:7897"
export no_proxy="localhost,127.0.0.1,192.168.0.0/16,10.0.0.0/8"

# 不要设置 ALL_PROXY（除非你安装了SOCKS支持）
# export ALL_PROXY="socks://127.0.0.1:7897/"  # ← 注释掉
```

## 快速参考

| 命令 | 说明 |
|------|------|
| `bash run_stage1_safe.sh --list` | 列出配置（自动处理代理） |
| `bash run_stage1_safe.sh [参数]` | 运行Stage 1（自动处理代理） |
| `unset ALL_PROXY all_proxy` | 手动禁用SOCKS代理 |
| `env \| grep -i proxy` | 查看当前代理设置 |

## 相关文件

- **安全启动脚本**: `/home/PRISM/PRISM/run_stage1_safe.sh`
- **代理修复指南**: `/home/PRISM/PRISM/PROXY_FIX_GUIDE.md`
- **Stage 1脚本**: `/home/PRISM/PRISM/ProtocolPlanner/run_stage1.py`

---

**推荐**: 使用 `run_stage1_safe.sh` 脚本，它会自动处理所有代理问题！
