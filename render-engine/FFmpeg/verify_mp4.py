"""Check the CDS MP4 delivery profile and decode the video and audio streams."""

import argparse
import json
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--height", type=int, required=True)
    parser.add_argument("--require-audio", action="store_true")
    args = parser.parse_args()
    path = args.video.resolve()
    try:
        if path.suffix.lower() != ".mp4":
            raise ValueError("Expected an .mp4 filename")
        probe = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_format", "-show_streams",
            "-of", "json", str(path),
        ])
        media = json.loads(probe)
        container = media.get("format", {})
        if "mp4" not in container.get("format_name", "").split(","):
            raise ValueError("Expected an MP4 container")
        if float(container.get("duration", 0)) <= 0:
            raise ValueError("Expected positive duration")
        streams = media["streams"]
        video = next((s for s in streams if s["codec_type"] == "video"
                      and not s.get("disposition", {}).get("attached_pic")), {})
        if (video.get("codec_name"), video.get("width"), video.get("height")) != (
            "h264", args.width, args.height,
        ):
            raise ValueError(f"Expected H.264 at {args.width} × {args.height}")
        audio = [stream for stream in streams if stream["codec_type"] == "audio"]
        if args.require_audio and not audio:
            raise ValueError("Expected an audio stream")
        if any(s.get("codec_name") != "aac" or s.get("sample_rate") != "48000"
               for s in audio):
            raise ValueError("Expected AAC audio at 48 kHz")
        subprocess.run([
            "ffmpeg", "-v", "error", "-xerror", "-nostdin", "-i", str(path),
            "-map", "0:V", "-map", "0:a?", "-f", "null", "-",
        ], check=True)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Verification failed: {error}\n")
    print(f"Verified {path.name} ({container['duration']} s)")


if __name__ == "__main__":
    main()
