#!/bin/bash
# 运行 Stage 1 脚本（禁用 SOCKS 代理）
# 用法: bash run_stage1_no_proxy.sh [参数...]

cd /home/PRISM/PRISM/ProtocolPlanner

# 临时禁用 SOCKS 代理，保留 HTTP 代理
unset ALL_PROXY all_proxy

# 运行脚本，传递所有参数
python run_stage1.py "$@"
