import os
import tkinter as tk
from tkinter import filedialog

import yt_dlp


def select_folder():
    """Open a folder selection window and return the selected path."""

    root = tk.Tk()
    root.withdraw()

    folder = filedialog.askdirectory(title="Select folder to save the media")

    root.destroy()
    return folder


def progress_hook(data):
    status = data.get("status")

    if status == "downloading":
        percentage = data.get("_percent_str", "0%")
        speed = data.get("_speed_str", "N/A")
        eta = data.get("_eta_str", "N/A")

        print(f"\rDownloading: {percentage} | "f"Speed: {speed} | "f"ETA: {eta}",end="",flush=True)

    elif status == "finished":

        print("\nDownload finished.")
        print("Processing media...")


def get_video_info(url):

    options = {"noplaylist": True,"quiet": True,"no_warnings": False,}

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url,download=False)

            return info

    except Exception as error:

        print("\nUnable to access this media.")
        print(f"Reason: {error}")

        return None


def download_video(url, save_folder):

    output_path = os.path.join(save_folder,"%(title)s.%(ext)s")

    options = {

        # Best available video + audio
        "format": "bestvideo+bestaudio/best",

        # Save inside selected folder
        "outtmpl": output_path,

        # Convert/merge final output into MP4 when possible
        "merge_output_format": "mp4",

        # Download only one video
        "noplaylist": True,

        # Display progress
        "progress_hooks": [
            progress_hook
        ],

        # Do not intentionally bypass access restrictions
        "ignoreerrors": False,
    }


    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url,download=False)

            if not info:
                print("Could not retrieve media information.")
                return

            title = info.get("title","Unknown title")
            duration = info.get("duration")
            uploader = info.get("uploader","Unknown")

            print("\n" + "=" * 60)
            print(f"Title    : {title}")
            print(f"Uploader : {uploader}")


            if duration:
                print(f"Duration : {duration} seconds")
            print("=" * 60)
            print("\nStarting download...\n")

            ydl.download([url])

        print("\n" + "=" * 60)
        print("Download completed successfully!")
        print(f"Saved to: {save_folder}")
        print("=" * 60)

    except yt_dlp.utils.DownloadError as error:

        error_message = str(error)

        print("\n" + "=" * 60)
        print("DOWNLOAD FAILED")
        print("=" * 60)

        print(f"\n{error_message}")

        print("\nIf the source requires DRM or a protected")
        print("license system, this downloader cannot bypass it.")

    except Exception as error:

        print("\nUnexpected error:")
        print(error)


def download_audio(url, save_folder):
    """Download audio from supported non-DRM media."""

    output_path = os.path.join(save_folder,"%(title)s.%(ext)s")

    options = {
        # Best available audio
        "format": "bestaudio/best",

        # Save to selected folder
        "outtmpl": output_path,

        # Convert audio to MP3 using FFmpeg
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],

        "noplaylist": True,

        "progress_hooks": [
            progress_hook
        ],
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:

            info = ydl.extract_info(url,download=False)

            print("\n" + "=" * 60)
            print(f"Title: {info.get('title')}")
            print("=" * 60)

            print("\nStarting audio download...\n")
            ydl.download([url])

        print("\n" + "=" * 60)
        print("Audio downloaded successfully!")
        print(f"Saved to: {save_folder}")
        print("=" * 60)


    except yt_dlp.utils.DownloadError as error:
        print("\nAudio download failed.")
        print(f"Reason: {error}")


    except Exception as error:
        print("\nUnexpected error:")
        print(error)


def main():
    print("=" * 60)
    print("              MEDIA DOWNLOADER")
    print("=" * 60)

    url = input("\nEnter video/audio URL: ").strip()

    if not url:
        print("URL cannot be empty.")
        return

    print("\nSelect where you want to save the media.")
    save_folder = select_folder()

    if not save_folder:
        print("No folder selected.")
        print("Download cancelled.")
        return

    print("\nSelected folder:")
    print(save_folder)

    print("\nChoose download type:")
    print("1. Video")
    print("2. Audio (MP3)")

    choice = input("\nEnter your choice (1/2): ").strip()

    if choice == "1":download_video(url,save_folder)
    elif choice == "2":

        download_audio(url,save_folder)

    else:
        print("\nInvalid choice.")


if __name__ == "__main__":
    main()