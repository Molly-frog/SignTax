import time
from pathlib import Path

import csv
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

BASE_DIR = Path(__file__).resolve().parent.parent.parent 
MODEL_PATH = BASE_DIR / "models" / "hand_landmarker.task"
DATA_DIR = BASE_DIR / "data"
CSV_PATH = DATA_DIR / "asl_data.csv"

mp_drawing = vision.drawing_utils
mp_drawing_styles = vision.drawing_styles
 
def create_hand_landmarker(model_path: Path = MODEL_PATH) -> vision.HandLandmarker:
    """Create a MediaPipe HandLandmarker configured for video stream frames."""
    options = vision.HandLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=str(model_path)),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=2,
    )
    return vision.HandLandmarker.create_from_options(options)


def run_webcam(model_path: Path = MODEL_PATH, camera_index: int = 0) -> None:
    """Capture webcam frames and print detected hand landmarks."""
    webcam = cv2.VideoCapture(camera_index)
    webcam.set(cv2.CAP_PROP_FRAME_WIDTH, 600)
    webcam.set(cv2.CAP_PROP_FRAME_HEIGHT, 600)

    last_timestamp_ms = -1

    try:
        with open(CSV_PATH, 'w') as csv_file:
            with create_hand_landmarker(model_path) as hand:
                while webcam.isOpened():
                    ret, frame = webcam.read()
                    if not ret:
                        break

                    flipped_frame = cv2.flip(frame, 1)
                    rgb_frame = cv2.cvtColor(flipped_frame, cv2.COLOR_BGR2RGB)
                    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

                    timestamp_ms = time.monotonic_ns() // 1_000_000
                    if timestamp_ms <= last_timestamp_ms:
                        timestamp_ms = last_timestamp_ms + 1
                    last_timestamp_ms = timestamp_ms

                    result = hand.detect_for_video(mp_image, timestamp_ms)

                    if result.hand_landmarks:
                        for hand_landmarks in result.hand_landmarks:
                            mp_drawing.draw_landmarks(
                                flipped_frame,
                                hand_landmarks,
                                vision.HandLandmarksConnections.HAND_CONNECTIONS,
                                mp_drawing_styles.get_default_hand_landmarks_style(),
                                mp_drawing_styles.get_default_hand_connections_style()
                            )

                    cv2.imshow("frame", flipped_frame)
                    key = cv2.waitKey(40) & 0xFF
                    
                    if key == 27:
                        break
                    elif (key >= ord('a') and key <= ord('z')) or (key >= ord('A') and key <= ord('Z')):
                        letter = chr(key).upper()
                        itemnum = 1
                        row = [letter]
                        for lm in result.hand_landmarks[0]:
                            row.append(f"{itemnum}[x:{lm.x}, y:{lm.y}, z:{lm.z}]")
                            itemnum += 1
                            
                        csv_writer = csv.writer(csv_file)
                        csv_writer.writerow(row) 

    finally:
        webcam.release()
        cv2.destroyAllWindows()


def main() -> None:
    """CLI entry point for webcam hand landmark detection. """
    run_webcam()


if __name__ == "__main__":
    main()