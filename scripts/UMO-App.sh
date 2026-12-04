#!/data/data/com.termux/files/usr/bin/bash
# UMO App Launcher - One tap home screen experience

# Start Flask if not already running
if ! pgrep -f "umo_flask.py" > /dev/null; then
    cd ~/umo-termux-core 2>/dev/null || cd ~/umo
    nohup python umo_flask.py > ~/umo/umo-flask.log 2>&1 &
    sleep 1.5
fi

# Build and copy full UMO prompt with memory
python ~/umo/activate_quick.py 2>/dev/null || python ~/umo-termux-core/scripts/activate_quick.py 2>/dev/null

# Open the interface
termux-open-url http://127.0.0.1:5000

# Optional feedback
termux-toast "UMO Activated" 2>/dev/null
