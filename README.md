![preview1](https://r2.fivemanage.com/WX5Hv6yMgODTgG2WF6rml/images/backgroundgithub.png)

# 📦 Multi Import Ordered DataStore — Roblox Open Cloud

Script Python untuk mengimpor **Ordered DataStore** ke Roblox secara massal dari file JSON, mendukung banyak datastore sekaligus dalam satu eksekusi.

---

## 📋 Daftar Isi

1. [Penjelasan Script](#-penjelasan-script)
2. [Instalasi Python](#-instalasi-python)
3. [Cara Membuat API Key](#-cara-membuat-api-key)
4. [Cara Mendapatkan Universe ID](#-cara-mendapatkan-universe-id)
5. [Cara Mendapatkan Nama DataStore](#-cara-mendapatkan-nama-datastore)
6. [Konfigurasi Script](#-konfigurasi-script)
7. [Format File JSON Input](#-format-file-json-input)
8. [Cara Menjalankan](#-cara-menjalankan)
9. [Alur Penggunaan yang Disarankan](#-alur-penggunaan-yang-disarankan)
10. [Contoh Output Terminal](#-contoh-output-terminal)
11. [Troubleshooting](#-troubleshooting)

---

## 🔍 Penjelasan Script

### Apa yang Dilakukan Script Ini?

Script `importordereddatastore_handle_banyak_data.py` membaca file JSON hasil export datastore dan mengirimkan datanya ke Roblox menggunakan **Roblox Open Cloud API**. Script ini dirancang khusus untuk tipe **Ordered DataStore** (bukan DataStore biasa).

### Fitur Utama

| Fitur | Keterangan |
|---|---|
| **Multi-DataStore** | Bisa mengimpor beberapa datastore sekaligus dalam satu run |
| **Auto-Conflict Handling** | Jika key sudah ada (HTTP 409), otomatis beralih ke PATCH untuk update |
| **Rate Limit Safe** | Delay 0.2 detik per request (~300 req/menit, sesuai batas Roblox) |
| **Progress Real-time** | Setiap entry ditampilkan statusnya secara langsung di terminal |
| **Laporan Akhir** | Menampilkan ringkasan berhasil/gagal per datastore |

### Cara Kerja Internal

```
Untuk setiap DataStore dalam daftar DATASTORES:
  Buka file JSON → Baca semua entry
    Untuk setiap entry (key, value):
      POST ke Roblox API (buat entry baru)
        Jika HTTP 409 (sudah ada) → PATCH (update nilai)
      Tunggu 0.2 detik
  Tampilkan ringkasan
```

### ⚠️ Peringatan Penting

> **PERHATIAN:** Script ini akan **menulis/menimpa data** di DataStore tujuan. Pastikan Universe ID yang diisi adalah benar sebelum menjalankan. Tidak ada konfirmasi ulang — script langsung berjalan begitu dieksekusi.

- Jangan jalankan di tempat (place) yang sedang live/production tanpa pengujian terlebih dahulu.
- Pastikan file JSON input sudah valid dan sesuai format.
- API Key harus memiliki permission **Write** untuk Ordered DataStore.

---

## 🐍 Instalasi Python

### 1. Download Python

Kunjungi **https://www.python.org/downloads/** dan klik tombol **"Download Python 3.x.x"** (versi terbaru).

### 2. Install Python (Windows)

1. Jalankan file `.exe` yang sudah didownload.
2. **PENTING:** Centang kotak **"Add Python to PATH"** di bagian bawah sebelum klik Install.

   ```
   ☑  Add Python 3.x to PATH   ← WAJIB dicentang
   ```

3. Klik **"Install Now"** dan tunggu hingga selesai.
4. Klik **"Close"**.

### 3. Verifikasi Instalasi

Buka **Command Prompt** atau **PowerShell**, lalu ketik:

```bash
python --version
```

Output yang diharapkan (versi bisa berbeda):
```
Python 3.12.3
```

Jika muncul error `'python' is not recognized`, coba:
```bash
py --version
```

### 4. Install Library `requests`

Script ini membutuhkan library `requests`. Install dengan perintah:

```bash
pip install requests
```

Verifikasi instalasi library:
```bash
pip show requests
```

Output yang diharapkan:
```
Name: requests
Version: 2.x.x
...
```

---

## 🔑 Cara Membuat API Key

API Key digunakan untuk mengautentikasi script saat mengakses Roblox Open Cloud API.

### Langkah 1 — Buka Creator Dashboard

Kunjungi **https://create.roblox.com/dashboard/credentials** dan login dengan akun Roblox kamu.

### Langkah 2 — Buat API Key Baru

1. Klik tombol **"Create API Key"** (pojok kanan atas).
2. Isi form berikut:
   - **Name:** Beri nama deskriptif, misalnya `Import DataStore Script`
   - **Description:** (opsional)

### Langkah 3 — Tambahkan Permission

Di bagian **"Access Permissions"**:

1. Klik **"Add API System"** → pilih **"ordered-data-stores"**
2. Klik **"Add Experience"** → cari dan pilih game/place kamu
3. Pada bagian **Operations**, centang:
   ```
   ☑  Read
   ☑  Write
   ```

### Langkah 4 — Atur Keamanan IP (Opsional tapi Disarankan)

Di bagian **"Accepted IP Addresses"**, kamu bisa mengisi IP spesifik atau biarkan `0.0.0.0/0` (semua IP) untuk kemudahan.

### Langkah 5 — Simpan API Key

1. Klik tombol **"Save & Generate Key"**.
2. **COPY dan simpan API Key yang muncul** — kunci ini hanya ditampilkan sekali!

   ```
   API Key kamu: rblx_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

> ⚠️ **Jangan pernah share API Key ke siapapun atau upload ke GitHub.**

---

## 🌐 Cara Mendapatkan Universe ID

Universe ID adalah identitas unik dari game/experience kamu di Roblox. Berbeda dengan Place ID.

### Cara 1 — Dari Creator Dashboard (Disarankan)

1. Buka **https://create.roblox.com/dashboard/creations**
2. Klik pada game yang ingin kamu gunakan.
3. Lihat URL browser, formatnya seperti ini:
   ```
   https://create.roblox.com/dashboard/creations/experiences/UNIVERSE_ID/overview
   ```
4. Angka di posisi `UNIVERSE_ID` itulah Universe ID kamu.

   **Contoh:**
   ```
   https://create.roblox.com/dashboard/creations/experiences/4483381587/overview
                                                              ↑
                                                        Universe ID: 4483381587
   ```

### Cara 2 — Konversi dari Place ID via API

Jika kamu hanya tahu **Place ID** (angka di URL game saat main), bisa konversi via API:

1. Buka browser dan akses URL ini (ganti `PLACE_ID` dengan Place ID kamu):
   ```
   https://apis.roblox.com/universes/v1/places/PLACE_ID/universe
   ```

   **Contoh:**
   ```
   https://apis.roblox.com/universes/v1/places/12345678/universe
   ```

2. Response JSON akan seperti ini:
   ```json
   {
     "universeId": 4483381587
   }
   ```

3. Nilai `universeId` itulah yang dimasukkan ke script.

---

## 🗄️ Cara Mendapatkan Nama DataStore

### Cara 1 — Dari Script Roblox Studio

Nama DataStore adalah nama yang kamu gunakan saat membuat DataStore di script Lua. Cari kode seperti ini di Roblox Studio:

```lua
-- Contoh kode Lua di Roblox Studio:
local DataStoreService = game:GetService("DataStoreService")

-- Ini adalah Ordered DataStore:
local levelStore   = DataStoreService:GetOrderedDataStore("LevelOrdered_v1")
local playtimeStore = DataStoreService:GetOrderedDataStore("PlaytimeOrdered_v1", "global")
--                                      ↑ NAMA DATASTORE        ↑ SCOPE (default: "global")
```

Nama yang kamu cari adalah string pertama dalam `GetOrderedDataStore(...)`.

### Cara 2 — Cek via Roblox Open Cloud API

Kamu bisa list semua Ordered DataStore yang ada di universe menggunakan perintah berikut (ganti nilai yang sesuai):

**Windows PowerShell:**
```powershell
$headers = @{ "x-api-key" = "API_KEY_KAMU" }
Invoke-RestMethod -Uri "https://apis.roblox.com/ordered-data-stores/v1/universes/UNIVERSE_ID/orderedDataStores" -Headers $headers
```

**Command Prompt / Terminal (curl):**
```bash
curl -H "x-api-key: API_KEY_KAMU" ^
  "https://apis.roblox.com/ordered-data-stores/v1/universes/UNIVERSE_ID/orderedDataStores"
```

Response akan berisi daftar nama datastore yang tersedia.

### Cara 3 — Dari File Hasil Export

Jika kamu sebelumnya sudah mengexport datastore, nama file JSON biasanya mencerminkan nama datastorenya, misalnya:
```
export_LevelOrdered_v1.json      → DataStore: "LevelOrdered_v1"
export_PlaytimeOrdered_v1.json   → DataStore: "PlaytimeOrdered_v1"
```

---

## ⚙️ Konfigurasi Script

Buka file `importordereddatastore_handle_banyak_data.py` dengan text editor (Notepad, VS Code, dll), lalu edit bagian **KONFIGURASI** di baris atas:

```python
# === KONFIGURASI ===
API_KEY     = "rblx_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
UNIVERSE_ID = "4483381587"   # Universe ID place TUJUAN
```

### Penjelasan Parameter

| Parameter | Tipe | Keterangan |
|---|---|---|
| `API_KEY` | `string` | API Key dari Creator Dashboard Roblox. Harus punya permission Write untuk ordered-data-stores. |
| `UNIVERSE_ID` | `string` | Universe ID dari experience/game tujuan tempat data akan diimpor. |

### Konfigurasi Daftar DataStore

Edit bagian `DATASTORES` untuk menentukan datastore mana saja yang ingin diimpor:

```python
DATASTORES = [
    ("LevelOrdered_v1",    "global", "export_LevelOrdered_v1.json"),
    ("PlaytimeOrdered_v1", "global", "export_PlaytimeOrdered_v1.json"),
    # tambah baris di sini untuk datastore lainnya
]
```

### Penjelasan Setiap Kolom di `DATASTORES`

| Posisi | Nama | Keterangan |
|---|---|---|
| 1 | `store_name` | Nama Ordered DataStore persis seperti yang ada di Roblox. Case-sensitive. |
| 2 | `scope` | Scope datastore. Umumnya `"global"`. Sesuaikan jika menggunakan scope kustom. |
| 3 | `input_file` | Nama file JSON yang berisi data untuk diimpor. File harus berada di folder yang sama dengan script. |

**Contoh menambah datastore baru:**
```python
DATASTORES = [
    ("LevelOrdered_v1",    "global", "export_LevelOrdered_v1.json"),
    ("PlaytimeOrdered_v1", "global", "export_PlaytimeOrdered_v1.json"),
    ("WinsOrdered_v1",     "global", "export_WinsOrdered_v1.json"),     # ← tambahan
    ("CoinsOrdered_v1",    "global", "export_CoinsOrdered_v1.json"),    # ← tambahan
]
```

---

## 📄 Format File JSON Input

File JSON input harus berupa array of objects dengan format berikut:

```json
[
  {
    "key": "Player_123456789",
    "value": 42
  },
  {
    "key": "Player_987654321",
    "value": 150
  }
]
```

### Penjelasan Field JSON

| Field | Tipe | Keterangan |
|---|---|---|
| `key` | `string` | Identifier entry di DataStore (biasanya User ID Roblox dalam format string). |
| `value` | `number` | Nilai numerik yang disimpan (harus integer untuk Ordered DataStore). |

> File JSON harus diletakkan **di folder yang sama** dengan file script `.py`.

---

## ▶️ Cara Menjalankan

### 1. Siapkan Semua File

Pastikan struktur folder seperti ini:
```
📁 folder-script/
├── 📄 importordereddatastore_handle_banyak_data.py
├── 📄 export_LevelOrdered_v1.json
├── 📄 export_PlaytimeOrdered_v1.json
└── 📄 (file JSON lainnya...)
```

### 2. Buka Terminal di Folder Script

**Cara 1 — File Explorer:**
- Buka folder script di File Explorer
- Klik pada address bar, ketik `cmd`, tekan Enter

**Cara 2 — PowerShell/CMD manual:**
```bash
# Ganti path sesuai lokasi folder kamu
cd "C:\Users\NamaKamu\Downloads\folder-script"
```

**Cara 3 — Klik kanan di folder:**
- Tahan `Shift` + klik kanan di dalam folder
- Pilih **"Open PowerShell window here"** atau **"Open in Terminal"**

### 3. Verifikasi Posisi Folder

```bash
# Windows CMD/PowerShell
dir

# Pastikan file .py dan file .json terlihat dalam daftar
```

### 4. Jalankan Script

```bash
python importordereddatastore_handle_banyak_data.py
```

Atau jika `python` tidak dikenal:
```bash
py importordereddatastore_handle_banyak_data.py
```

---

## 🔄 Alur Penggunaan yang Disarankan

Untuk menghindari kesalahan yang tidak bisa dibalik, ikuti urutan ini:

```
Langkah 1 ─── Verifikasi file JSON input
              Buka file JSON, pastikan format benar dan data sesuai ekspektasi.

Langkah 2 ─── Cek konfigurasi script
              Pastikan API_KEY, UNIVERSE_ID, nama store, scope, dan nama file sudah benar.

Langkah 3 ─── TEST dengan 1 entry dulu (DRY RUN manual)
              Edit file JSON sementara, sisakan hanya 1-2 entry.
              Jalankan script dan verifikasi hasilnya di Roblox Studio.

Langkah 4 ─── Verifikasi di Roblox Studio
              Buka game, cek apakah data entry test sudah masuk dengan benar.

Langkah 5 ─── Jalankan import penuh
              Kembalikan file JSON ke data lengkap, jalankan script untuk semua data.

Langkah 6 ─── Verifikasi akhir
              Cek beberapa entry secara acak di Roblox Studio untuk memastikan
              semua data terimport dengan benar.
```

---

## 💻 Contoh Output Terminal

### Output Normal (Berhasil)

```
=== IMPORT: LevelOrdered_v1 (scope=global) ===
  [IMPORT 1/250] OK: key=Player_111222333 value=45
  [IMPORT 2/250] OK: key=Player_444555666 value=120
  [IMPORT 3/250] OK: key=Player_777888999 value=8
  ...
  [IMPORT 250/250] OK: key=Player_112233445 value=77
  [DONE] Berhasil: 250 | Gagal: 0

=== IMPORT: PlaytimeOrdered_v1 (scope=global) ===
  [IMPORT 1/250] OK: key=Player_111222333 value=3600
  [IMPORT 2/250] OK: key=Player_444555666 value=18000
  ...
  [DONE] Berhasil: 250 | Gagal: 0

=== SEMUA IMPORT SELESAI ===
```

### Output Saat Ada Konflik (Entry Sudah Ada, Auto-Update)

```
=== IMPORT: LevelOrdered_v1 (scope=global) ===
  [IMPORT 1/250] OK: key=Player_111222333 value=45
  [IMPORT 2/250] OK: key=Player_444555666 value=120   ← ini sebenarnya hasil PATCH (update)
  ...
```

> Catatan: Saat key sudah ada (HTTP 409), script otomatis beralih ke PATCH. Output tetap menampilkan `OK` karena operasi berhasil.

### Output Saat Ada Error

```
=== IMPORT: LevelOrdered_v1 (scope=global) ===
  [IMPORT 1/250] OK: key=Player_111222333 value=45
  [IMPORT 2/250] GAGAL: key=Player_444555666 | 403 - {"code":"INSUFFICIENT_SCOPE",...}
  ...
  [DONE] Berhasil: 249 | Gagal: 1
```

---

## 🛠️ Troubleshooting

### ❌ `ModuleNotFoundError: No module named 'requests'`

**Penyebab:** Library `requests` belum diinstall.

**Solusi:**
```bash
pip install requests
```

---

### ❌ `python` is not recognized as an internal or external command

**Penyebab:** Python belum ditambahkan ke PATH saat instalasi.

**Solusi A:** Gunakan `py` sebagai pengganti `python`:
```bash
py importordereddatastore_handle_banyak_data.py
```

**Solusi B:** Reinstall Python dan centang **"Add Python to PATH"**.

---

### ❌ `FileNotFoundError: [Errno 2] No such file or directory: 'export_xxx.json'`

**Penyebab:** File JSON input tidak ditemukan di folder yang sama dengan script.

**Solusi:**
- Pastikan file JSON ada di folder yang sama dengan file `.py`.
- Cek ejaan nama file di variabel `DATASTORES` — harus persis sama termasuk huruf besar/kecil.

---

### ❌ HTTP `401` — Unauthorized

**Penyebab:** API Key salah atau tidak valid.

**Solusi:**
- Pastikan `API_KEY` diisi dengan benar tanpa spasi tambahan.
- Cek apakah API Key sudah expired atau dihapus di Creator Dashboard.
- Buat API Key baru jika perlu.

---

### ❌ HTTP `403` — Forbidden / Insufficient Scope

**Penyebab:** API Key tidak punya permission yang cukup.

**Solusi:**
- Buka Creator Dashboard → API Keys → Edit API Key kamu.
- Pastikan permission **Write** untuk `ordered-data-stores` sudah diaktifkan.
- Pastikan experience yang benar sudah ditambahkan ke API Key.

---

### ❌ HTTP `400` — Bad Request

**Penyebab:** Format data salah atau nama DataStore/scope tidak sesuai.

**Solusi:**
- Cek nama `store_name` dan `scope` di variabel `DATASTORES`, pastikan persis sama dengan yang ada di Roblox.
- Pastikan nilai `value` di file JSON adalah bilangan bulat (integer), bukan desimal atau string.
- Cek format file JSON sudah valid (tidak ada koma berlebih, tanda kutip yang benar, dll).

---

### ❌ HTTP `429` — Too Many Requests

**Penyebab:** Melebihi batas rate limit Roblox API.

**Solusi:**
- Script sudah memiliki delay 0.2 detik, namun bisa ditambah jika masih kena limit.
- Edit baris `time.sleep(0.2)` menjadi `time.sleep(0.5)` untuk memperlambat request.

---

### ❌ `json.JSONDecodeError`

**Penyebab:** File JSON input tidak valid/corrupt.

**Solusi:**
- Buka file JSON di VS Code atau editor lain yang punya syntax highlighting.
- Atau validasi online di **https://jsonlint.com/** — paste isi file dan klik "Validate JSON".

---

## 📝 Catatan Tambahan

- Script ini hanya untuk **Ordered DataStore** (`GetOrderedDataStore`). Tidak kompatibel dengan DataStore biasa (`GetDataStore`).
- Ordered DataStore hanya menerima nilai **integer** (bilangan bulat positif).
- Maksimal batas Roblox API untuk Ordered DataStore adalah **300 request per menit** per Universe.
