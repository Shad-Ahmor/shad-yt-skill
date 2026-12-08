#!/usr/bin/env python3
"""yt_folder_probe.py - Inspect a creator's video folder for shad-yt-skill.

Probes all .mp4/.mov files (resolution, fps, duration, audio), detects .srt/.vtt
transcripts, generates a 5s-interval timeline contact sheet for the primary video,
and runs yt-edit/deadair.py + yt-chapters/chapters.py if a transcript is found.
"""
import glob
import os
import subprocess
import sys


def probe_video(path):
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration,size:stream=codec_type,width,height,r_frame_rate,sample_rate",
            "-of",
            "default=noprint_wrappers=1",
            path,
        ],
        capture_output=True,
        text=True,
    )
    return res.stdout.strip()


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 yt_folder_probe.py <VIDEO_FOLDER>")
        sys.exit(1)

    folder = os.path.abspath(sys.argv[1])
    if not os.path.isdir(folder):
        print(f"Error: Not a directory: {folder}")
        sys.exit(1)

    videos = sorted(
        glob.glob(os.path.join(folder, "*.mp4"))
        + glob.glob(os.path.join(folder, "*.mov"))
    )
    srts = sorted(
        glob.glob(os.path.join(folder, "*.srt"))
        + glob.glob(os.path.join(folder, "*.vtt"))
    )

    print(f"=== FOLDER: {folder} ===")
    print(f"Videos found ({len(videos)}):")
    for v in videos:
        print(f"\n--- {os.path.basename(v)} ---")
        print(probe_video(v))

    print(f"\nTranscripts found ({len(srts)}):")
    for s in srts:
        print(f"  - {os.path.basename(s)}")

    if videos:
        primary = max(videos, key=os.path.getsize)
        grid_out = "/tmp/shad_yt_probe_timeline.jpg"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                primary,
                "-vf",
                "fps=1/5,scale=320:180,tile=5x4",
                "-frames:v",
                "1",
                grid_out,
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if os.path.exists(grid_out):
            print(f"\nTimeline grid saved: {grid_out} (from {os.path.basename(primary)})")

    if srts:
        srt = srts[0]
        deadair = os.path.expanduser("~/.gemini/config/skills/yt-edit/deadair.py")
        chapters = os.path.expanduser("~/.gemini/config/plugins/youtube-agent/skills/yt-chapters/chapters.py")
        if os.path.exists(deadair):
            print("\n=== DEAD-AIR & EDIT REPORT ===")
            subprocess.run(["python3", deadair, srt, "--floor", "0.35"])
        if os.path.exists(chapters):
            print("\n=== CHAPTER BOUNDARIES ===")
            subprocess.run(["python3", chapters, srt, "--target", "5"])


if __name__ == "__main__":
    main()
