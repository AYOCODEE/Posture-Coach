"""All settings in one place. This is the only module that reads environment variables."""

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from posture_coach.errors import PostureCoachError

PROJECT_ROOT = Path(__file__).resolve().parents[2]

POSE_MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/pose_landmarker/"
    "pose_landmarker_lite/float16/latest/pose_landmarker_lite.task"
)


@dataclass(frozen=True)
class Settings:
    camera_index: int = 0
    frame_width: int = 640
    frame_height: int = 480
    pose_model_path: Path = PROJECT_ROOT / "models" / "pose_landmarker_lite.task"
    classifier_path: Path = PROJECT_ROOT / "models" / "posture_clf.joblib"
    sessions_dir: Path = PROJECT_ROOT / "data" / "sessions"
    min_visibility: float = 0.5
    alert_after_seconds: float = 30.0

    @classmethod
    def from_env(cls) -> "Settings":
        defaults = cls()
        return cls(
            camera_index=_int_env("POSTURE_CAMERA_INDEX", defaults.camera_index),
            pose_model_path=Path(os.getenv("POSTURE_POSE_MODEL", defaults.pose_model_path)),
            classifier_path=Path(os.getenv("POSTURE_CLASSIFIER", defaults.classifier_path)),
            sessions_dir=Path(os.getenv("POSTURE_SESSIONS_DIR", defaults.sessions_dir)),
            alert_after_seconds=_float_env("POSTURE_ALERT_SECONDS", defaults.alert_after_seconds),
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings.from_env()


def _int_env(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return int(raw)
    except ValueError as exc:
        raise PostureCoachError(f"{name} must be a whole number, got {raw!r}") from exc


def _float_env(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return float(raw)
    except ValueError as exc:
        raise PostureCoachError(f"{name} must be a number, got {raw!r}") from exc
