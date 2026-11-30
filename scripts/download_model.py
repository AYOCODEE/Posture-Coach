"""Download the MediaPipe pose model into models/ (run once after cloning)."""

import sys
import urllib.request

from posture_coach.config import POSE_MODEL_URL, get_settings


def main() -> int:
    target = get_settings().pose_model_path
    if target.exists():
        print(f"Already present: {target}")
        return 0
    target.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {POSE_MODEL_URL}")
    # Download to a temp name first so an interrupted download never leaves a half file that looks valid.
    partial = target.with_suffix(".part")
    urllib.request.urlretrieve(POSE_MODEL_URL, partial)
    partial.replace(target)
    print(f"Saved {target} ({target.stat().st_size / 1e6:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
