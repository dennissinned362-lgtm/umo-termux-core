#!/data/data/com.termux/files/usr/bin/bash
# UMO Auto-start on boot
# Place this in ~/.termux/boot/umo-boot.sh

sleep 8
termux-wake-lock

# Start the Flask UI in background
cd ~/umo-termux-core 2>/dev/null || cd ~/umo
nohup python umo_flask.py > ~/umo/umo-flask.log 2>&1 &

# Persistent high-priority notification (front of screen access)
termux-notification \
  --id umo \
  --title "UMO Online" \
  --content "Universal Master Orchestrator is running" \
  --priority max \
  --ongoing \
  --button1 "Open UI" \
  --button1-action "termux-open-url http://127.0.0.1:5000" \
  --button2 "Activate Prompt" \
  --button2-action "python ~/umo/activate_quick.py"
