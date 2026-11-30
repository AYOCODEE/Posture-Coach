class PostureCoachError(Exception):
    """Base class, so callers can catch every app error with one except clause."""


class CameraError(PostureCoachError):
    """The webcam could not be opened or stopped returning frames."""


class ModelNotFoundError(PostureCoachError):
    """A model file (MediaPipe .task or trained classifier) is missing."""


class DataError(PostureCoachError):
    """A recording is empty, malformed, or unusable for training."""
