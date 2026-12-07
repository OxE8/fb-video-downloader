# fb-video-downloader-android

> **Python script to download Facebook videos directly to `/sdcard/Download` on Android via Termux — public & private videos, auto folder creation, best MP4 quality.**

---

## Features

- Facebook video URL input করলে সরাসরি `/sdcard/Download` এ MP4 নামিয়ে দেয়
- Folder না থাকলে automatically create করে
- Public video, Reels, Watch — সব support করে
- Private video এর জন্য cookie support আছে
- Real-time progress — percent, speed, ETA দেখায়
- `fb.watch` short URL ও চলে
- Argument বা interactive input দুভাবেই চলে
- `yt-dlp` না থাকলে auto-install করে নেয়

---

## Requirements

| Dependency | Version |
|---|---|
| Python | 3.8+ |
| yt-dlp | latest (auto-installs) |
| ffmpeg | Termux — video+audio merge এর জন্য |
| Termux | Any recent build |
| Storage permission | Required |

---

## Setup (Termux)

```bash
# Step 1 — storage permission
termux-setup-storage

# Step 2 — Python + ffmpeg
pkg update && pkg install python ffmpeg -y

# Step 3 — yt-dlp
pip install yt-dlp

# Step 4 — script নামাও
git clone https://github.com/YOUR_USERNAME/fb-video-downloader-android
cd fb-video-downloader-android
```

---

## Usage

**Interactive mode:**
```bash
python fb_downloader.py
# তারপর Facebook URL paste করো
```

**Direct argument:**
```bash
python fb_downloader.py "https://www.facebook.com/watch?v=XXXXXXXXX"
python fb_downloader.py "https://fb.watch/XXXXXXX/"
python fb_downloader.py "https://www.facebook.com/reel/XXXXXXXXX"
```

**Output example:**
```
[*] Directory exists: /sdcard/Download
[*] Fetching info: https://www.facebook.com/watch?v=...
[+] Title    : Video Title Here
[+] Duration : 3m 24s
[*] Downloading to: /sdcard/Download
[>] 72.4% | Speed: 1.87 MiB/s | ETA: 8s
[+] Done: /sdcard/Download/Video Title Here.mp4
```

---

## Private Video Download (Cookie Method)

Private বা login-required video এর জন্য browser cookies দরকার।

### Step 1 — Browser extension install করো
- Chrome/Firefox এ **"Get cookies.txt LOCALLY"** extension install করো

### Step 2 — Facebook এ login করো

### Step 3 — Cookie export করো
- facebook.com এ গিয়ে extension থেকে cookies export করো
- File নাম দাও: `fb_cookies.txt`
- `/sdcard/Download/fb_cookies.txt` এ রাখো

### Step 4 — Script এ uncomment করো
`fb_downloader.py` খোলো, এই line টা uncomment করো:
```python
# "cookiefile": "/sdcard/Download/fb_cookies.txt",
```
হয়ে যাবে:
```python
"cookiefile": "/sdcard/Download/fb_cookies.txt",
```

---

## Supported URL Types

| URL Type | Example |
|---|---|
| Watch video | `facebook.com/watch?v=123` |
| Short URL | `fb.watch/abc123/` |
| Reel | `facebook.com/reel/123` |
| Profile video | `facebook.com/username/videos/123` |
| Group video | `facebook.com/groups/.../videos/123` |

---

## How It Works

```
URL Input
   │
   ▼
os.makedirs() ←── /sdcard/Download না থাকলে create
   │
   ▼
yt-dlp extract_info()  ←── metadata fetch
   │
   ▼
Format Selection
   └── bestvideo[ext=mp4] + bestaudio[ext=m4a]  ← DASH streams
       fallback → best[ext=mp4]
       fallback → best available
   │
   ▼
ffmpeg merge ←── video + audio combine
   │
   ▼
/sdcard/Download/VideoTitle.mp4
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `Permission denied: /sdcard/Download` | `termux-setup-storage` রান করো |
| `yt-dlp not found` | `pip install yt-dlp` |
| `Merge requires ffmpeg` | `pkg install ffmpeg -y` |
| Private video error | Cookie method follow করো (উপরে দেখো) |
| `Unable to extract video data` | `pip install -U yt-dlp` — latest version নাও |
| Video plays but no sound | ffmpeg install করো, আবার চালাও |

---

## Notes

- `/sdcard/Download` বদলাতে চাইলে script এর `DOWNLOAD_DIR` variable পরিবর্তন করো
- Facebook মাঝে মাঝে yt-dlp কে block করে — `pip install -U yt-dlp` দিয়ে update করলে ঠিক হয়
- Reels এর title অনেক সময় generic হয় — manually rename করতে হবে

---

## Disclaimer

This tool uses `yt-dlp`, an open-source project. Download only content you have the right to download. Respect Facebook's Terms of Service.
