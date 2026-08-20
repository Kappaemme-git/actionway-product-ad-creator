#!/usr/bin/env python3

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Error: Pillow is required to render crisp text overlays.", file=sys.stderr)
    sys.exit(1)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Compose Actionway video, voiceover, music, and crisp overlays into a vertical product ad."
    )
    parser.add_argument("--video", required=True, help="Generated motion video")
    parser.add_argument("--output", required=True, help="Final MP4 path")
    parser.add_argument("--voice", help="Optional voiceover audio")
    parser.add_argument("--music", help="Optional background music")
    parser.add_argument("--headline", help="Optional top overlay")
    parser.add_argument("--cta", help="Optional bottom overlay")
    parser.add_argument("--duration", type=float, default=5, help="Output duration in seconds")
    parser.add_argument("--width", type=int, default=720, help="Output width")
    parser.add_argument("--height", type=int, default=1280, help="Output height")
    parser.add_argument("--font", help="Optional TrueType/OpenType font path")
    parser.add_argument("--dry-run", action="store_true", help="Print ffmpeg arguments")
    return parser.parse_args()


def require_file(path, label):
    resolved = Path(path).expanduser().resolve()
    if not resolved.is_file():
        raise FileNotFoundError(f"{label} not found: {resolved}")
    return resolved


def load_font(size, explicit=None):
    candidates = []
    if explicit:
        candidates.append(str(Path(explicit).expanduser().resolve()))
    candidates.extend(
        [
            "Arial.ttf",
            "DejaVuSans-Bold.ttf",
            "LiberationSans-Bold.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        ]
    )
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size=size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    words = text.split()
    if not words:
        return []
    lines = []
    current = words[0]
    for word in words[1:]:
        proposed = f"{current} {word}"
        box = draw.textbbox((0, 0), proposed, font=font)
        if box[2] - box[0] <= max_width:
            current = proposed
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def draw_label(draw, text, font, width, y, anchor):
    lines = wrap_text(draw, text, font, int(width * 0.82))
    if not lines:
        return
    spacing = max(8, int(font.size * 0.22)) if hasattr(font, "size") else 8
    boxes = [draw.textbbox((0, 0), line, font=font) for line in lines]
    text_width = max(box[2] - box[0] for box in boxes)
    line_height = max(box[3] - box[1] for box in boxes)
    text_height = line_height * len(lines) + spacing * (len(lines) - 1)
    padding_x = 28
    padding_y = 20
    left = int((width - text_width) / 2) - padding_x
    right = int((width + text_width) / 2) + padding_x
    if anchor == "bottom":
        top = int(y - text_height - padding_y * 2)
    else:
        top = int(y)
    bottom = top + text_height + padding_y * 2
    draw.rounded_rectangle((left, top, right, bottom), radius=24, fill=(0, 0, 0, 178))
    cursor_y = top + padding_y
    for line, box in zip(lines, boxes):
        line_width = box[2] - box[0]
        draw.text(
            ((width - line_width) / 2, cursor_y),
            line,
            font=font,
            fill=(255, 255, 255, 255),
            stroke_width=1,
            stroke_fill=(0, 0, 0, 220),
        )
        cursor_y += line_height + spacing


def create_overlay(path, args):
    overlay = Image.new("RGBA", (args.width, args.height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    if args.headline:
        draw_label(draw, args.headline, load_font(42, args.font), args.width, 66, "top")
    if args.cta:
        draw_label(draw, args.cta, load_font(38, args.font), args.width, args.height - 60, "bottom")
    overlay.save(path)


def build_ffmpeg_args(args, overlay_path=None):
    video = require_file(args.video, "Video")
    voice = require_file(args.voice, "Voiceover") if args.voice else None
    music = require_file(args.music, "Music") if args.music else None
    output = Path(args.output).expanduser().resolve()

    if args.duration <= 0 or args.width <= 0 or args.height <= 0:
        raise ValueError("duration, width, and height must be positive")

    command = ["-y", "-stream_loop", "-1", "-i", str(video)]
    voice_index = None
    music_index = None
    input_index = 1

    if voice:
        voice_index = input_index
        command.extend(["-i", str(voice)])
        input_index += 1
    if music:
        music_index = input_index
        command.extend(["-stream_loop", "-1", "-i", str(music)])
        input_index += 1

    overlay_index = None
    if overlay_path:
        overlay_index = input_index
        command.extend(["-loop", "1", "-i", str(overlay_path)])

    base_filter = (
        f"[0:v]scale={args.width}:{args.height}:force_original_aspect_ratio=increase,"
        f"crop={args.width}:{args.height},setsar=1,format=rgba[base]"
    )
    filters = [base_filter]
    if overlay_index is not None:
        filters.append(f"[base][{overlay_index}:v]overlay=0:0:shortest=0,format=yuv420p[vout]")
    else:
        filters.append("[base]format=yuv420p[vout]")

    audio_map = None
    if voice_index is not None and music_index is not None:
        filters.append(f"[{voice_index}:a]volume=1.0[voice]")
        filters.append(f"[{music_index}:a]volume=0.16[music]")
        filters.append("[voice][music]amix=inputs=2:duration=longest:dropout_transition=1[aout]")
        audio_map = "[aout]"
    elif voice_index is not None:
        filters.append(f"[{voice_index}:a]volume=1.0[aout]")
        audio_map = "[aout]"
    elif music_index is not None:
        filters.append(f"[{music_index}:a]volume=0.22[aout]")
        audio_map = "[aout]"

    command.extend(["-filter_complex", ";".join(filters), "-map", "[vout]"])
    if audio_map:
        command.extend(["-map", audio_map, "-c:a", "aac", "-b:a", "192k"])
    else:
        command.append("-an")
    command.extend(
        [
            "-t",
            str(args.duration),
            "-r",
            "30",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(output),
        ]
    )
    return command, output


def main():
    args = parse_args()
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("ffmpeg is required but was not found on PATH")

    with tempfile.TemporaryDirectory(prefix="product-ad-overlay-") as temp:
        overlay_path = None
        if args.headline or args.cta:
            overlay_path = Path(temp) / "overlay.png"
            create_overlay(overlay_path, args)
        command, output = build_ffmpeg_args(args, overlay_path)
        if args.dry_run:
            print(json.dumps({"command": "ffmpeg", "args": command}, indent=2))
            return
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", *command], check=True)
        print(f"Created {output}")


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
