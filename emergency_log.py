import hashlib
import json
import time
import os

OFFLINE_FILE = "offline_logs.json"
BLOCKCHAIN_FILE = "blockchain.json"

# Utility function to create hash
def create_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

# Load JSON safely
def load_json(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []

# Save JSON
def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

# STEP 1: Offline emergency access logging
def log_emergency_access(patient_id, doctor_id, reason):
    logs = load_json(OFFLINE_FILE)
    previous_hash = logs[-1]["current_hash"] if logs else "GENESIS"

    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    raw_data = patient_id + doctor_id + timestamp + reason + previous_hash
    current_hash = create_hash(raw_data)

    log = {
        "patient_id": create_hash(patient_id),
        "doctor_id": doctor_id,
        "timestamp": timestamp,
        "reason": reason,
        "previous_hash": previous_hash,
        "current_hash": current_hash
    }

    logs.append(log)
    save_json(OFFLINE_FILE, logs)
    print("✅ Emergency access logged OFFLINE")

# STEP 2: Verify log integrity
def verify_logs(logs):
    for i in range(1, len(logs)):
        expected_hash = create_hash(
            logs[i]["patient_id"] +
            logs[i]["doctor_id"] +
            logs[i]["timestamp"] +
            logs[i]["reason"] +
            logs[i]["previous_hash"]
        )
        if expected_hash != logs[i]["current_hash"]:
            return False
    return True

# STEP 3: Sync offline logs to blockchain
def sync_to_blockchain():
    offline_logs = load_json(OFFLINE_FILE)
    if not offline_logs:
        print("ℹ️ No offline logs to sync")
        return

    if not verify_logs(offline_logs):
        print("❌ Tampering detected! Sync aborted.")
        return

    blockchain = load_json(BLOCKCHAIN_FILE)
    blockchain.extend(offline_logs)

    save_json(BLOCKCHAIN_FILE, blockchain)
    save_json(OFFLINE_FILE, [])  # clear offline logs
    print("🔗 Offline logs synced to BLOCKCHAIN")

# MENU
while True:
    print("\n--- Emergency Access Logging System ---")
    print("1. Log Emergency Access (Offline)")
    print("2. Sync Logs to Blockchain (Online)")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        pid = input("Enter Patient ID: ")
        did = input("Enter Doctor ID: ")
        reason = input("Enter Access Reason: ")
        log_emergency_access(pid, did, reason)

    elif choice == "2":
        sync_to_blockchain()

    elif choice == "3":
        break

    else:
        print("Invalid choice")