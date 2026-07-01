import requests
import json
import time

# === KONFIGURASI ===
API_KEY     = ""
UNIVERSE_ID = ""   # Universe ID place TUJUAN

# === DAFTAR DATASTORE YANG INGIN DI-IMPORT ===
# Format: (store_name, scope, input_file)
DATASTORES = [
    ("Bagileaderboard_Donatedexv13",    "global", "Bagileaderboard_Donatedexv13.json"),
    # tambah baris di sini untuk datastore lainnya
]
# =============================================

HEADERS = {"x-api-key": API_KEY, "Content-Type": "application/json"}

for store_name, scope, input_file in DATASTORES:
    print(f"\n=== IMPORT: {store_name} (scope={scope}) ===")
    BASE_URL = f"https://apis.roblox.com/ordered-data-stores/v1/universes/{UNIVERSE_ID}/orderedDataStores/{store_name}/scopes/{scope}/entries"

    with open(input_file, "r") as f:
        data = json.load(f)

    success_count = 0
    fail_count    = 0

    for i, entry in enumerate(data):
        key   = entry["key"]
        value = int(entry["value"])

        res = requests.post(
            BASE_URL,
            headers=HEADERS,
            params={"id": key},
            json={"value": value}
        )

        if res.status_code == 409:
            res = requests.patch(
                f"{BASE_URL}/{key}",
                headers=HEADERS,
                json={"value": value}
            )

        if res.status_code in (200, 201):
            success_count += 1
            print(f"  [IMPORT {i+1}/{len(data)}] OK: key={key} value={value}")
        else:
            fail_count += 1
            print(f"  [IMPORT {i+1}/{len(data)}] GAGAL: key={key} | {res.status_code} - {res.text}")

        time.sleep(0.2)  # ~300 req/menit limit

    print(f"  [DONE] Berhasil: {success_count} | Gagal: {fail_count}")

print("\n=== SEMUA IMPORT SELESAI ===")

