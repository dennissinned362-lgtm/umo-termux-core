# Scavenger AR Edge — Termux Step-by-Step (safe)

No root. Undo by deleting ~/scavenger and ~/scavenger_logs.

## 1 Update
```bash
pkg update -y && pkg upgrade -y
```

## 2 Packages
```bash
pkg install -y python git
```

## 3 Get code
```bash
cd ~
git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git
mkdir -p ~/scavenger
cp -r ~/umo-termux-core/scavenger/edge ~/scavenger/edge
```

## 4 Bootstrap
```bash
cd ~/scavenger/edge
chmod +x termux_bootstrap.sh
bash termux_bootstrap.sh
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

## 5 Smoke test
```bash
export PYTHONPATH="$HOME/scavenger/edge:$PYTHONPATH"
python scoring.py
```

## 6 Field
```bash
scavenger-dig --cool 0.78 --lat 34.0336 --lon -93.6714
scavenger-score --id s001 --cool 0.82 --flags GLASSY_ICE_SPECULAR,HILLOCK_NODULE,TRIGON_MICRO,MICRO_SPIKE --size 6.2
```

Logs: ~/scavenger_logs/field.jsonl

## 7 Update later
```bash
cd ~/umo-termux-core && git pull
cp -r ~/umo-termux-core/scavenger/edge/* ~/scavenger/edge/
```
