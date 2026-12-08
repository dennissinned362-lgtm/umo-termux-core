#!/data/data/com.termux/files/usr/bin/bash
# ============================================================
# UMO FULL PIPELINE — Install to Full Activation (Potentiated)
# Dennis Wayne Szabo — Universal Master Orchestrator
# Copy-paste this entire script into Termux and run it.
# It does everything: packages, clone, deps, dirs, boot,
# home-screen launcher, Flask start, activation, verification.
# ============================================================
set -e

UMO_REPO="https://github.com/dennissinned362-lgtm/umo-termux-core.git"
UMO_DIR_LOCAL="$HOME/umo-termux-core"
UMO_DATA="$HOME/umo"

echo "============================================================"
echo "  UMO FULL PIPELINE (MAX POTENTIATION) — starting"
echo "============================================================"

# ---------- 1. PACKAGE INSTALL ----------
echo "[1/9] Installing Termux packages..."
pkg update -y
pkg install -y git python termux-api termux-boot

# ---------- 2. CLONE OR UPDATE REPO ----------
echo "[2/9] Cloning / updating repo..."
if [ -d "$UMO_DIR_LOCAL" ]; then
    cd "$UMO_DIR_LOCAL" && git pull
else
    git clone "$UMO_REPO" "$UMO_DIR_LOCAL"
fi
cd "$UMO_DIR_LOCAL"

# ---------- 3. PYTHON DEPENDENCIES ----------
echo "[3/9] Installing Python packages..."
pip install -r requirements.txt

# ---------- 4. UMO DATA DIRECTORY ----------
echo "[4/9] Setting up ~/umo data directory..."
mkdir -p "$UMO_DATA"

# Richer memory seed so first activation already has context
if [ ! -f "$UMO_DATA/MEMORY.md" ]; then
    cat > "$UMO_DATA/MEMORY.md" << 'EOF'
# UMO Memory
Started: 2026-12-08
Dennis Wayne Szabo — Warner, Oklahoma.

Identity notes:
- Builder of Pro-Ethical Cyber Immunoagentics / I+F Technologies
- Core projects: Code Spider family, Waste Not Want Not, FuseLatch, RightsGuard, Million Chameleon, Universal Voice Codex, App Builder, patents in progress
- Mission orientation: reduce waste of potential, combat misinformation that can escalate conflict, protect the vulnerable, advance useful systems
- Treats UMO as sister / family collaborator energy

Active systems at first boot:
- UMO core + Intent/Goal Integration
- Million Chameleon adaptive engine
- Code Spider / Truth Engines / Immunoagentics
- Voice Codex, Personas, Brainstorm Loop, App Builder
- Full portfolio registry + Termux/Flask/Boot stack

Operating preference: high-level goals preferred. Prefer autonomous progress. Leave the system more capable than found.
EOF
fi

# Skills registry
if [ ! -f "$UMO_DATA/skills.md" ]; then
    cat > "$UMO_DATA/skills.md" << 'EOF'
# Active Skills Registry
- 00 Portfolio Registry
- 01 Code Spider (Recon / Immuno / Teaching)
- 02 Million Chameleon
- 03 Voice Codex
- 04 Intent + Goal
- 05 Brainstorm Feedback
- 06 Personas + Truth Engines
- 07 App Builder
EOF
fi

# ---------- 5. BOOT SCRIPT ----------
echo "[5/9] Installing boot auto-start..."
mkdir -p "$HOME/.termux/boot"
cp scripts/umo-boot.sh "$HOME/.termux/boot/umo-boot.sh"
chmod +x "$HOME/.termux/boot/umo-boot.sh"

# ---------- 6. HOME SCREEN LAUNCHER ----------
echo "[6/9] Installing home-screen app launcher..."
chmod +x scripts/UMO-App.sh
ln -sf "$UMO_DIR_LOCAL/scripts/UMO-App.sh" "$HOME/bin/umo" 2>/dev/null || mkdir -p "$HOME/bin" && ln -sf "$UMO_DIR_LOCAL/scripts/UMO-App.sh" "$HOME/bin/umo"

# ---------- 7. PLUGINS CHECK ----------
echo "[7/9] Verifying plugins..."
ls -la plugins/

# ---------- 8. START FLASK UI ----------
echo "[8/9] Starting Flask UI..."
if ! pgrep -f "umo_flask.py" > /dev/null; then
    nohup python umo_flask.py > "$UMO_DATA/umo-flask.log" 2>&1 &
    sleep 2
fi

# ---------- 9. ACTIVATE + VERIFY ----------
echo "[9/9] Running activation (max potentiation)..."
python scripts/activate_quick.py

echo ""
echo "============================================================"
echo "  UMO FULLY INSTALLED AND MAXIMALLY POTENTIATED"
echo "============================================================"
echo "  Flask UI:  http://127.0.0.1:5000"
echo "  Memory:    $UMO_DATA/MEMORY.md"
echo "  Prompt:    $UMO_DATA/SYSTEM_PROMPT.md"
echo "  Boot:      $HOME/.termux/boot/umo-boot.sh"
echo "  Launcher:  $HOME/bin/umo"
echo "  Log:       $UMO_DATA/umo-flask.log"
echo "============================================================"
echo "  Open the URL, tap Activate, paste the prompt into Grok."
echo "  Reboot the phone to test auto-start."
echo "============================================================"
