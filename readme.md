# YouTube Video Downloader

A simple YouTube Video Downloader built with Python. The application uses `yt-dlp` to download videos and Tkinter to allow the user to select the download location.

## Features

- Download YouTube videos
- Supports YouTube video URLs
- Select download location using a folder picker
- Automatically saves the downloaded video
- Simple command-line interface
- Uses `yt-dlp` for video extraction and downloading
- Uses Tkinter for folder selection

## Technologies Used

- Python
- yt-dlp
- Tkinter
- Deno

## Project Structure

```text
Youtube Downloader/
│
├── main.py
├── README.md
└── requirements.txt
Installation
1. Clone the Repository
git clone https://github.com/shweshd/youtube-downloader.git
2. Open the Project
cd youtube-downloader
3. Install Python Dependencies
pip install -r requirements.txt
4. Install Deno

Deno is used as the JavaScript runtime required by yt-dlp for YouTube extraction.

On Windows:

winget install DenoLand.Deno

Verify the installation:

deno --version
Usage

Run the program:

python main.py

Enter a YouTube video URL when prompted:

Enter the YouTube Video URL: https://www.youtube.com/watch?v=...

Then select the folder where you want to save the video.

The downloaded video will be saved in the selected folder.

Example
Enter the YouTube Video URL: https://youtu.be/example

Selected folder: C:/Users/YourName/Downloads

Connecting to YouTube...
Started Download...

Video downloaded successfully!
Requirements
Python 3.x
yt-dlp
Deno
Windows, macOS, or Linux
Disclaimer

This project is intended for educational purposes.

Only download content that you have permission to download and use. Respect YouTube's Terms of Service and applicable copyright laws.

Author

Shwesh Dubey

GitHub: https://github.com/shweshd