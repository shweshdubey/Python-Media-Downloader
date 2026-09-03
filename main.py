import yt_dlp
import tkinter as tk
from tkinter import filedialog
import os


def download_video(url, save_path):
    try:
        print("\nConnecting to YouTube...")

        options = {
            # Save the video in the selected folder
            "outtmpl": os.path.join(
                save_path,
                "%(title)s.%(ext)s"
            ),

            # Let yt-dlp choose an available format
            "format": "best",

            # Use Deno as the JavaScript runtime
            "js_runtimes": {
                "deno": {}
            },

            # Allow yt-dlp to get the EJS challenge solver
            "remote_components": {
                "ejs": "npm"
            }
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            print("Started Download...\n")
            ydl.download([url])

        print("\nVideo downloaded successfully!")
        print(f"Saved in: {save_path}")

    except Exception as e:
        print(f"\nError: {e}")


def open_file_dialog():
    folder = filedialog.askdirectory(
        title="Select Download Folder"
    )

    if folder:
        print(f"Selected folder: {folder}")

    return folder


if __name__ == "__main__":

    # Create hidden Tkinter window
    root = tk.Tk()
    root.withdraw()

    # Get YouTube URL
    video_url = input(
        "Enter the YouTube Video URL: "
    ).strip()

    if not video_url:
        print("URL cannot be empty.")
        exit()

    # Select download folder
    save_dir = open_file_dialog()

    if save_dir:
        download_video(video_url, save_dir)
    else:
        print("No save location selected.")