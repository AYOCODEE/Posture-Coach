"""Brief step 1: open the webcam, run MediaPipe Pose, print a few landmarks. Press q to quit."""

import time

import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

from posture_coach.config import get_settings

settings = get_settings()

options = vision.PoseLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(settings.pose_model_path)),
    running_mode=vision.RunningMode.VIDEO,
    num_poses=1,
)

# The landmarks we care about for posture. The number is the landmark's index in MediaPipe's list of 33.
WATCH = {
    "nose": vision.PoseLandmark.NOSE,
    "l_ear": vision.PoseLandmark.LEFT_EAR,
    "r_ear": vision.PoseLandmark.RIGHT_EAR,
    "l_shoulder": vision.PoseLandmark.LEFT_SHOULDER,
    "r_shoulder": vision.PoseLandmark.RIGHT_SHOULDER,
}

cap = cv2.VideoCapture(settings. camera_index)
start = time.perf_counter()

with vision.PoseLandmarker.create_from_options(options) as landmarker:
    while True:
        ok, frame_bgr = cap.read()
        if not ok:
            print("Could not read from the camera")
            break

        # TODO(you) 1: OpenCV gives colours in BGR order, MediaPipe expects RGB.
        #   Convert it with cv2.cvtColor(...). Hint: look for a cv2.COLOR_..._2... constant.
        frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)

        # TODO(you) 2: wrap the RGB array in a MediaPipe image:
        #   mp.Image(image_format=mp.ImageFormat.SRGB, data=...)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)

        # TODO(you) 3: run the model. In VIDEO mode it needs a timestamp in milliseconds that always increases.
        #   Work out timestamp_ms from `start` and time.perf_counter(), then call
        #   landmarker.detect_for_video(mp_image, timestamp_ms)
        timestamp_ms = int((time.perf_counter() - start) * 1000)
        result = landmarker.detect_for_video(mp_image, timestamp_ms)

        # TODO(you) 4: result.pose_landmarks is a list of people; each person is a list of 33 landmarks.
        #   If at least one person was found, take the first one and, for each name in WATCH,
        #   print the name with that landmark's .x, .y (rounded to 3 decimals) and .visibility.
        #   If nobody was found, print "no person".
        if result.pose_landmarks:
            person = result.pose_landmarks[0]
            parts = []
            for name, idx in WATCH.items():
                lm = person[idx]
                parts.append(f"{name}: x={lm.x:.3f} y={lm.y:.3f} vis={lm.visibility:.2f}")
            print(" | ".join(parts))
        else:
            print("no person")

        cv2.imshow("print_landmarks (q to quit)", frame_bgr)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()
