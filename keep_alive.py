# ============================================================
#   keep_alive.py
#   Run this on your laptop to keep the Render server awake
#   It pings your API every 10 minutes so it never sleeps
#
#   Command: python keep_alive.py
#   (run this in background while your laptop is on)
# ============================================================

import requests
import time

# 👇 PASTE YOUR RENDER URL HERE after you deploy
RENDER_URL = "https://walkwise-posture-api.onrender.com/health"

print("Keep-alive started! Pinging every 10 minutes...")
print(f"URL: {RENDER_URL}")
print("Press Ctrl+C to stop\n")

while True:
    try:
        r = requests.get(RENDER_URL, timeout=30)
        print(f"✅ Server alive! Status: {r.status_code} | Time: {time.strftime('%H:%M:%S')}")
    except Exception as e:
        print(f"⚠️  Ping failed: {e}")
    time.sleep(600)  # ping every 10 minutes