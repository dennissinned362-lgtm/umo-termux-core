#!/data/data/com.termux/files/usr/bin/bash
# Scavenger AR Edge — Termux bootstrap (safe, reversible)
set -euo pipefail
EDGE_DIR="${SCAVENGER_EDGE_DIR:-$HOME/scavenger/edge}"
LOG_DIR="${SCAVENGER_LOG_DIR:-$HOME/scavenger_logs}"
echo "[Scavenger] Edge dir: $EDGE_DIR"
mkdir -p "$LOG_DIR" "$EDGE_DIR"
if [ ! -f "$EDGE_DIR/scoring.py" ]; then
  echo "[Scavenger] WARNING: scoring.py not found in $EDGE_DIR"
  exit 1
fi
cd "$EDGE_DIR"
export PYTHONPATH="$EDGE_DIR:${PYTHONPATH:-}"
python3 scoring.py | head -40
mkdir -p "$HOME/bin"
cat > "$HOME/bin/scavenger-score" << EOF
#!/data/data/com.termux/files/usr/bin/bash
export PYTHONPATH="$EDGE_DIR:\${PYTHONPATH:-}"
exec python3 "$EDGE_DIR/cli_flags.py" score --log "$LOG_DIR/field.jsonl" "\$@"
EOF
cat > "$HOME/bin/scavenger-dig" << EOF
#!/data/data/com.termux/files/usr/bin/bash
export PYTHONPATH="$EDGE_DIR:\${PYTHONPATH:-}"
exec python3 "$EDGE_DIR/cli_flags.py" dig --log "$LOG_DIR/field.jsonl" "\$@"
EOF
chmod +x "$HOME/bin/scavenger-score" "$HOME/bin/scavenger-dig"
echo "[Scavenger] Bootstrap done."
