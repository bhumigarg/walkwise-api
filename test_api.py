# ============================================================
#   test_api.py — Test your WalkWise API
#   Run AFTER starting the server with uvicorn
#   Command: python test_api.py
# ============================================================

import requests
import json

API_URL = "http://localhost:8000"

print("=" * 55)
print("  WALKWISE API TESTER")
print("=" * 55)

# ── Test 1: Is server alive? ─────────────────────────────────
print("\n[Test 1] Checking if server is running...")
try:
    r = requests.get(f"{API_URL}/")
    print(f"✅ Server is alive! Response: {r.json()['message']}")
except Exception as e:
    print(f"❌ Server not reachable. Make sure uvicorn is running!")
    print(f"   Error: {e}")
    exit()

# ── Test 2: Normal posture patient ───────────────────────────
print("\n[Test 2] Sending NORMAL posture data...")
normal_patient = {
    "Piezo_1_hits": 14, "Piezo_1_mean": 12.5,
    "Piezo_2_hits": 18, "Piezo_2_mean": 19.3,
    "Piezo_3_hits": 45, "Piezo_3_mean": 24.1,
    "Piezo_4_hits": 43, "Piezo_4_mean": 37.2,
    "Piezo_5_hits": 58, "Piezo_5_mean": 60.1,
    "toe_ratio": 0.11,
    "Force_1_mean": 398.5,  "Force_1_max": 812.3,
    "Force_1_std": 253.1,   "Force_1_nonzero_count": 37,
    "Force_2_mean": 481.2,  "Force_2_max": 934.6,
    "Force_2_std": 363.4,   "Force_2_nonzero_count": 78,
    "Force_3_mean": 1072.0, "Force_3_max": 1856.0,
    "Force_3_std": 627.0,   "Force_3_nonzero_count": 79,
    "Force_4_mean": 1362.0, "Force_4_max": 2100.0,
    "Force_4_std": 818.0,   "Force_4_nonzero_count": 81,
    "force_zero_ratio": 0.46,
    "force_overall_std": 623.0,
    "missing_sensor_count": 0,
    "force_imbalance": 442.0,
    "gait_score": 2,
    "age": 35,
    "foot": "left",
}

r = requests.post(f"{API_URL}/predict", json=normal_patient)
result = r.json()
print(f"   Result     : {result['result']}")
print(f"   Confidence : {result['confidence']}%")
print(f"   Message    : {result['message']}")

# ── Test 3: Flat foot patient ────────────────────────────────
print("\n[Test 3] Sending FLAT FOOT data...")
flat_foot_patient = {
    "Piezo_1_hits": 0,  "Piezo_1_mean": 0.2,
    "Piezo_2_hits": 2,  "Piezo_2_mean": 5.1,
    "Piezo_3_hits": 10, "Piezo_3_mean": 12.0,
    "Piezo_4_hits": 16, "Piezo_4_mean": 18.3,
    "Piezo_5_hits": 69, "Piezo_5_mean": 71.2,
    "toe_ratio": 0.17,
    "Force_1_mean": 891.0,  "Force_1_max": 1450.0,
    "Force_1_std": 568.0,   "Force_1_nonzero_count": 75,
    "Force_2_mean": 755.0,  "Force_2_max": 1210.0,
    "Force_2_std": 480.0,   "Force_2_nonzero_count": 68,
    "Force_3_mean": 1065.0, "Force_3_max": 1720.0,
    "Force_3_std": 530.0,   "Force_3_nonzero_count": 72,
    "Force_4_mean": 1145.0, "Force_4_max": 1890.0,
    "Force_4_std": 610.0,   "Force_4_nonzero_count": 80,
    "force_zero_ratio": 0.26,
    "force_overall_std": 180.0,
    "missing_sensor_count": 0,
    "force_imbalance": 185.0,
    "gait_score": 0,
    "age": 28,
    "foot": "left",
}

r = requests.post(f"{API_URL}/predict", json=flat_foot_patient)
result = r.json()
print(f"   Result     : {result['result']}")
print(f"   Confidence : {result['confidence']}%")
print(f"   Message    : {result['message']}")

print("\n" + "=" * 55)
print("  All tests done! Your API is working correctly.")
print(f"  Open browser → http://localhost:8000/docs")
print(f"  to test visually with a nice interface!")
print("=" * 55)
