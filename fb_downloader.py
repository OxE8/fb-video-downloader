#!/usr/bin/env python3
# language: Python 3.8+, target: Android (Termux), output: /sdcard/Download

import os
import sys

try:
    import yt_dlp
except ImportError:
    os.system("pip install yt-dlp -q")
    import yt_dlp

DOWNLOAD_DIR = "/sdcard/Download"

def ensure_dir(path: str) -> None:
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
        print(f"[+] Created directory: {path}")
    else:
        print(f"[*] Directory exists: {path}")

def progress_hook(d: dict) -> None:
    if d["status"] == "downloading":
        percent = d.get("_percent_str", "?%").strip()
        speed   = d.get("_speed_str", "? KiB/s").strip()
        eta     = d.get("_eta_str", "?s").strip()
        print(f"\r[>] {percent} | Speed: {speed} | ETA: {eta}   ", end="", flush=True)
    elif d["status"] == "finished":
        print(f"\n[+] Done: {d['filename']}")

def download_fb_video(url: str, output_dir: str) -> None:
    ydl_opts = {
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "merge_output_format": "mp4",
        "noplaylist": False,          # Facebook reels/watch playlists support
        "quiet": False,
        "no_warnings": False,
        "progress_hooks": [progress_hook],
        # Facebook needs cookies for private/logged-in videos
        # Uncomment below and export cookies from browser if needed:
        # "cookiefile": "/sdcard/Download/fb_cookies.txt",
        "http_headers": {
            "User-Agent": (
                "Mozilla/5.0 (Linux; Android 13; Redmi) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Mobile Safari/537.36"
            ),
            "Referer": "https://www.facebook.com/",
        },
        "extractor_args": {
            "facebook": {
                "formats": ["dash", "hls", "direct"],
            }
        },
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"[*] Fetching info: {url}")
        try:
            info = ydl.extract_info(url, download=False)
            title    = info.get("title", "fb_video")
            duration = info.get("duration", 0)
            print(f"[+] Title    : {title}")
            if duration:
                print(f"[+] Duration : {duration // 60}m {duration % 60}s")
            print(f"[*] Downloading to: {output_dir}")
            ydl.download([url])
        except yt_dlp.utils.DownloadError as e:
            print(f"[-] Download failed: {e}")
            print("[!] If video is private, add cookies:")
            print("    1. Install 'Get cookies.txt LOCALLY' browser extension")
            print("    2. Export facebook.com cookies as fb_cookies.txt")
            print("    3. Place in /sdcard/Download/fb_cookies.txt")
            print("    4. Uncomment cookiefile line in this script")

def main() -> None:
    ensure_dir(DOWNLOAD_DIR)

    if len(sys.argv) > 1:
        url = sys.argv[1].strip()
    else:
        url = input("Facebook video URL: ").strip()

    if not url:
        print("[-] No URL provided. Exiting.")
        sys.exit(1)

    if "facebook.com" not in url and "fb.watch" not in url and "fb.com" not in url:
        print("[!] Warning: URL doesn't look like a Facebook link. Trying anyway...")

    download_fb_video(url, DOWNLOAD_DIR)

if __name__ == "__main__":
    main()
