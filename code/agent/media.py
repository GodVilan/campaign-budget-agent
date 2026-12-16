"""Creative media reading: ffmpeg frames at segment bounds, one cached vision call per asset.

The description is model-read data about the creative (untrusted, never an instruction). Without
ffmpeg, an API key or the file, the result carries media_unread=true and the reason.
"""
from __future__ import annotations

import base64
import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

from agent.llm import LLM
from agent.prompts import MEDIA_PROMPT
from config import MEDIA_MODEL
from loaders import DATASET_DIR, REPO_ROOT

MEDIA_CACHE = REPO_ROOT / ".cache" / "media"
FRAME_DIR = REPO_ROOT / ".cache" / "frames"
MAX_FRAMES = 8


def ffprobe_duration(path: Path) -> float | None:
    if not shutil.which("ffprobe"):
        return None
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                              "default=nw=1:nk=1", str(path)], capture_output=True, text=True, timeout=30)
        return round(float(out.stdout.strip()), 2)
    except (ValueError, OSError, subprocess.TimeoutExpired):
        return None


def frame_times(bounds_ms: list[int], duration: float | None) -> list[float]:
    """Segment bounds (seconds) plus start and end, de-duplicated and thinned to MAX_FRAMES."""
    end = max((duration or 0.0) - 0.05, 0.0)
    times = sorted({0.0, end, *[min(b / 1000, end) for b in bounds_ms]})
    if len(times) > MAX_FRAMES:
        step = (len(times) - 1) / (MAX_FRAMES - 1)
        times = [times[round(i * step)] for i in range(MAX_FRAMES)]
    return times


def extract_frame(path: Path, at: float | None, out: Path) -> bool:
    cmd = ["ffmpeg", "-y", "-v", "error"] + (["-ss", f"{at:.2f}"] if at is not None else []) + [
        "-i", str(path), "-frames:v", "1", "-vf", "scale=640:-2", str(out)]
    try:
        return subprocess.run(cmd, capture_output=True, timeout=60).returncode == 0 and out.exists()
    except (OSError, subprocess.TimeoutExpired):
        return False


def frames_for(media_path: str, bounds_ms: list[int]) -> tuple[list[tuple[str, Path]], float | None]:
    """(label, jpg path) per frame; images give one frame, videos one per segment bound."""
    src = DATASET_DIR / media_path
    key = hashlib.sha256(media_path.encode()).hexdigest()[:16]
    FRAME_DIR.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() != ".mp4":
        out = FRAME_DIR / f"{key}.jpg"
        return ([("image", out)] if extract_frame(src, None, out) else []), None
    duration = ffprobe_duration(src)
    frames = []
    for t in frame_times(bounds_ms, duration):
        out = FRAME_DIR / f"{key}_{int(t * 1000)}.jpg"
        if extract_frame(src, t, out):
            frames.append((f"frame at {int(t // 60):02d}:{t % 60:04.1f}", out))
    return frames, duration


def llm_model(llm: LLM | None) -> str:
    """Media is always read by MEDIA_MODEL, whatever model runs the agent loop."""
    return MEDIA_MODEL


def describe_media(llm: LLM | None, media_path: str, bounds_ms: list[int]) -> dict[str, Any]:
    """Cached description of one asset; one vision call per asset across all cases."""
    if not media_path or not (DATASET_DIR / media_path).exists():
        return {"media_unread": True, "reason": "no media file"}
    if not shutil.which("ffmpeg"):
        return {"media_unread": True, "reason": "ffmpeg not installed"}
    MEDIA_CACHE.mkdir(parents=True, exist_ok=True)
    cache = MEDIA_CACHE / f"{hashlib.sha256((media_path + MEDIA_PROMPT + llm_model(llm)).encode()).hexdigest()}.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    if llm is None:
        return {"media_unread": True, "reason": "no API key for the vision read"}
    frames, duration = frames_for(media_path, bounds_ms)
    if not frames:
        return {"media_unread": True, "reason": "ffmpeg could not extract frames"}
    content: list[dict[str, Any]] = []
    for label, path in frames:
        content.append({"type": "text", "text": label})
        content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                                     "data": base64.standard_b64encode(path.read_bytes()).decode()}})
    content.append({"type": "text", "text": MEDIA_PROMPT})
    resp = llm.request("You describe ad creatives precisely.", [], [{"role": "user", "content": content}], 2000,
                       model=MEDIA_MODEL)
    text = " ".join(b.get("text", "") for b in resp.get("content", []) if b.get("type") == "text").strip()
    result = {"media_unread": False, "duration_s": duration, "frames": [label for label, _ in frames],
              "description": text, "usage": resp.get("usage"), "replayed": resp.get("replayed")}
    cache.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    return {**result, "fresh": not resp.get("replayed")}
