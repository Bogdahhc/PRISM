# PRISM 快速开始指南

## 当前状态 (2026-04-02)

### ✅ 已完成
- [x] README文档更新（避开根目录安装）
- [x] 环境配置脚本 (`setup_env.sh`, `check_dependencies.sh`)
- [x] 基础环境（Conda, Docker, NVIDIA GPU, Claude CLI）

### ⚠️ 需要完成
- [ ] Stage 1: API密钥配置
- [ ] Stage 2: Isaac Sim安装（遇到下载校验错误）
- [ ] Stage 2: MADSci环境
- [ ] Docker Compose安装

## 立即执行（优先级从高到低）

### 1. 配置API密钥（5分钟）
```bash
cd /home/PRISM/PRISM
cp ProtocolPlanner/.env.example ProtocolPlanner/.env
nano ProtocolPlanner/.env
```

添加你的API密钥：
- MINIMAX_API_KEY
- GLM_API_KEY
- OPENAI_API_KEY（可选）
- ANTHROPIC_API_KEY（可选）

### 2. 安装Docker Compose（2分钟）
```bash
sudo apt-get update
sudo apt-get install docker-compose-plugin
```

或手动安装：
```bash
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 3. 手动安装Isaac Sim（30分钟）
```bash
cd /home/PRISM/PRISM

# 方案A: 使用提供的脚本
bash install-isaacsim-manual.sh

# 方案B: 手动安装
cd ProtocolGenerator/Code
python3.11 -m venv .venv-isaacsim
source .venv-isaacsim/bin/activate
pip install --upgrade pip
pip install --extra-index-url https://pypi.nvidia.com/ isaacsim[all,extscache]==5.1.0
pip install -r requirements-isaacsim.in
```

### 4. 安装MADSci环境（10分钟）
```bash
cd /home/PRISM/PRISM/ProtocolGenerator/Code
./setup-madsci.sh
```

### 5. 验证安装
```bash
cd /home/PRISM/PRISM
source setup_env.sh
bash check_dependencies.sh
```

## 测试PRISM

### Stage 1测试
```bash
cd /home/PRISM/PRISM
source setup_env.sh
cd ProtocolPlanner

# 列出可用配置
python run_stage1.py --list

# 运行测试
python run_stage1.py --experiment pcr --paradigm constrained --model glm-5
```

### Stage 2测试
```bash
cd /home/PRISM/PRISM/ProtocolGenerator/Code
source .venv-isaacsim/bin/activate

# 测试Isaac Sim
python -c "import isaacsim; print('✓ Isaac Sim OK')"

# 运行PRISM项目
bash projects/prism/run.sh
```

## 故障排除

### Isaac Sim安装失败（SHA256不匹配）
**问题**: 下载的wheel文件校验失败

**解决方案**:
1. 清除缓存: `rm -rf ~/.cache/uv`
2. 使用手动安装: `bash install-isaacsim-manual.sh`
3. 或直接使用pip: `pip install --extra-index-url https://pypi.nvidia.com/ isaacsim==5.1.0`

### Docker权限问题
```bash
sudo usermod -aG docker $USER
# 注销并重新登录
```

### Python版本不匹配
```bash
# 使用Conda创建正确的Python版本
conda create -n py311 python=3.11
conda activate py311
```

## 文件位置

- 主README: `/home/PRISM/PRISM/README.md`
- 配置状态: `/home/PRISM/PRISM/ISAAC_SIM_INSTALL.md`
- 环境设置: `/home/PRISM/PRISM/setup_env.sh`
- 依赖检查: `/home/PRISM/PRISM/check_dependencies.sh`
- Isaac Sim手动安装: `/home/PRISM/PRISM/install-isaacsim-manual.sh`

## 需要帮助？

1. 查看README: `cat README.md`
2. 运行依赖检查: `bash check_dependencies.sh`
3. 查看详细状态: `cat ISAAC_SIM_INSTALL.md`

## 预计完成时间

- API密钥配置: 5分钟
- Docker Compose: 2分钟
- Isaac Sim安装: 30分钟
- MADSci环境: 10分钟
- 验证测试: 5分钟

**总计: 约50-60分钟**
