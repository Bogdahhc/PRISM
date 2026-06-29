# PRISM reproduction

This repository contains a localized PRISM reproduction and extension for
protocol planning, protocol generation, Isaac Sim validation, and MADSci-based
robotic laboratory simulation.

The main project lives in [`PRISM/`](./PRISM/). Start with:

- [`PRISM/README.md`](./PRISM/README.md): current local README and usage guide
- [`PRISM/PRISM本地魔改版配置及运行指南.md`](./PRISM/PRISM本地魔改版配置及运行指南.md): detailed local modification notes
- [`PRISM/ProtocolGenerator/Code/README.md`](./PRISM/ProtocolGenerator/Code/README.md): Stage 2 Isaac Sim + MADSci setup

Typical entry points:

```bash
cd /home/PRISM/PRISM

# Stage 1 only
python run_prism.py --experiment pcr --paradigm open-ended --model minimax-m2 --stage1-only

# Dry-run the Stage 1 -> Stage 2 handoff
python run_prism.py --experiment pcr --paradigm open-ended --model minimax-m2 --direct-simulation --dry-run

# Stage 2 direct simulation
cd ProtocolGenerator/Code
bash projects/prism/run.sh
```

Do not commit real API keys. Configure local keys in
`PRISM/ProtocolPlanner/.env`.
