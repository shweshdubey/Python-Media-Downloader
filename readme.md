# Python Media Downloader

A simple and user-friendly **Python command-line media downloader** that uses `yt-dlp` to download supported, non-DRM video and audio content from a URL.

The application allows users to select where they want to save the media, choose between video or audio downloads, view basic media information, and monitor download progress directly from the terminal.

For video downloads, the program selects the best available video and audio streams and uses **FFmpeg** to merge them when required. For audio downloads, it extracts the audio and converts it to **MP3** format.

> **Note:** This project does not bypass DRM or protected license systems. Use it only for media you are authorized to download and in accordance with the source platform's terms.

---

## Features

- Download supported non-DRM videos
- Download supported audio as MP3
- Select download location using a folder-selection window
- Display media title before downloading
- Display uploader and duration for videos
- Real-time download progress
- Display download speed and ETA
- Automatically merge video and audio streams
- Convert audio to MP3 using FFmpeg
- Prevent playlist downloads
- Handle download and runtime errors

---

## Tech Stack

- **Python** — Core programming language
- **yt-dlp** — Media extraction and downloading
- **FFmpeg** — Media merging and audio conversion
- **Tkinter** — Folder selection dialog
- **OS** — File path management

---

# How to Run

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Python-Media-Downloader.git
````

Go into the project directory:

```bash
cd Python-Media-Downloader
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

Install `yt-dlp`:

```bash
pip install yt-dlp
```

Or, if `requirements.txt` is included:

```bash
pip install -r requirements.txt
```

---

## 4. Install FFmpeg

FFmpeg is required for:

* Merging separate video and audio streams
* Converting audio to MP3

### Windows

```bash
winget install Gyan.FFmpeg
```

Verify the installation:

```bash
ffmpeg -version
```

---

## 5. Run the Application

```bash
python media_downloader.py
```

The program will ask for a media URL:

```text
Enter video/audio URL:
```

Paste the URL and press **Enter**.

---

# How It Works

### Step 1 — Enter URL

Enter the URL of the supported media you want to download.

### Step 2 — Select Folder

A folder-selection window will open.

Choose where you want the downloaded media to be saved.

### Step 3 — Choose Download Type

```text
1. Video
2. Audio (MP3)
```

Choose:

* `1` for video
* `2` for MP3 audio

### Step 4 — Download

The program retrieves the media information and starts downloading.

During the download, you can see:

```text
Downloading: 45.2% | Speed: 5.20MiB/s | ETA: 00:15
```

---

# Project Structure

```text
Python-Media-Downloader/
│
├── main.py
└── README.md
```

### Main Files

**`media_downloader.py`**

Contains the complete downloader application, including:

* URL handling
* Folder selection
* Media information
* Video downloading
* Audio downloading
* Progress tracking
* Error handling

**`requirements.txt`**

Contains the Python dependencies required by the project.

**`.gitignore`**

Prevents unnecessary files such as virtual environments and downloaded media from being pushed to GitHub.

---

# Video Download

The application uses:

```python
"format": "bestvideo+bestaudio/best"
```

This selects the best available video and audio streams.

If video and audio are provided separately, FFmpeg merges them into the final output.

The output is configured to use MP4 when possible.

---

# Audio Download

For audio downloads, the application uses:

```python
"format": "bestaudio/best"
```

FFmpeg then extracts the audio and converts it to:

```text
MP3 — 192 kbps
```

---

# Error Handling

The application handles common `yt-dlp` download errors and unexpected Python errors.

For example, if a download cannot be completed, the program displays an error message instead of immediately crashing.

Sources that require DRM or protected license systems are not bypassed.

---

# Requirements

Before running the project, make sure you have:

* Python 3.9+
* `pip`
* FFmpeg
* Internet connection
* A supported media URL

---

# Future Improvements

Planned improvements:

* [ ] Graphical User Interface
* [ ] Video quality selection
* [ ] Audio quality selection
* [ ] Download history
* [ ] Download queue
* [ ] Better progress bar
* [ ] Thumbnail preview
* [ ] Web-based interface
* [ ] FastAPI backend

---

# Disclaimer

This project is intended for **educational and personal use**.

Only download media that you have permission or legal rights to download. Do not use this software to bypass DRM, license systems, access controls, or platform restrictions.

---

# Author

**Shwesh Dubey**

* GitHub: [https://github.com/shweshd](https://github.com/shweshd)
* Portfolio: [https://shweshd.github.io/Portfolio/](https://shweshd.github.io/Portfolio/)

```
