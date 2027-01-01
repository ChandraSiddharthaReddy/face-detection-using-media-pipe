import os
import time

import cv2
import mediapipe as mp
from flask import Flask, Response, render_template

app = Flask(__name__)

# Camera and detector settings can be adjusted with environment variables.
CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", "0"))
CAMERA_WIDTH = int(os.getenv("CAMERA_WIDTH", "640"))
CAMERA_HEIGHT = int(os.getenv("CAMERA_HEIGHT", "480"))
MODEL_SELECTION = int(os.getenv("MODEL_SELECTION", "0"))  # 0: near, 1: farther away
MIN_DETECTION_CONFIDENCE = float(os.getenv("FACE_CONFIDENCE", "0.60"))

if MODEL_SELECTION not in (0, 1):
    raise ValueError("MODEL_SELECTION must be 0 (near) or 1 (far).")
if not 0.0 <= MIN_DETECTION_CONFIDENCE <= 1.0:
    raise ValueError("FACE_CONFIDENCE must be between 0.0 and 1.0.")

mp_face_detection = mp.solutions.face_detection


def generate_frames():
    camera = cv2.VideoCapture(CAMERA_INDEX)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)
    # Keep the newest frame instead of building a long queue on slower computers.
    camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    if not camera.isOpened():
        camera.release()
        raise RuntimeError(
            "Webcam could not be opened. Check the camera connection, permissions, "
            "and CAMERA_INDEX."
        )

    previous_time = time.perf_counter()
    smoothed_fps = 0.0

    try:
        with mp_face_detection.FaceDetection(
            model_selection=MODEL_SELECTION,
            min_detection_confidence=MIN_DETECTION_CONFIDENCE,
        ) as detector:
            while True:
                success, frame = camera.read()
                if not success:
                    break

                # Mark the input as read-only and convert BGR to RGB for MediaPipe.
                frame.flags.writeable = False
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = detector.process(rgb_frame)
                frame.flags.writeable = True

                face_count = len(results.detections) if results.detections else 0
                height, width = frame.shape[:2]

                if results.detections:
                    for detection in results.detections:
                        box = detection.location_data.relative_bounding_box
                        x1 = max(0, int(box.xmin * width))
                        y1 = max(0, int(box.ymin * height))
                        x2 = min(width - 1, int((box.xmin + box.width) * width))
                        y2 = min(height - 1, int((box.ymin + box.height) * height))
                        score = detection.score[0] if detection.score else 0.0

                        cv2.rectangle(frame, (x1, y1), (x2, y2), (80, 255, 180), 2)
                        cv2.putText(
                            frame, f"Face {score:.0%}",
                            (x1, max(24, y1 - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.55, (80, 255, 180), 2,
                        )

                now = time.perf_counter()
                elapsed = now - previous_time
                previous_time = now
                instant_fps = 1.0 / elapsed if elapsed > 0 else 0.0
                smoothed_fps = (
                    instant_fps if smoothed_fps == 0.0
                    else 0.85 * smoothed_fps + 0.15 * instant_fps
                )

                cv2.rectangle(frame, (10, 10), (245, 78), (8, 16, 22), -1)
                cv2.putText(
                    frame, f"FACES: {face_count}", (22, 37),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, (80, 255, 180), 2,
                )
                cv2.putText(
                    frame, f"FPS: {smoothed_fps:.1f}", (22, 64),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (235, 245, 250), 2,
                )

                # Slightly lower JPEG quality reduces network/encoding overhead.
                encoded, buffer = cv2.imencode(
                    ".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 82]
                )
                if not encoded:
                    continue

                yield (
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n\r\n"
                    + buffer.tobytes() + b"\r\n"
                )
    finally:
        camera.release()


@app.route("/")
def home():
    return render_template(
        "index.html",
        camera_width=CAMERA_WIDTH,
        camera_height=CAMERA_HEIGHT,
        confidence=MIN_DETECTION_CONFIDENCE,
        model_range="Near camera" if MODEL_SELECTION == 0 else "Farther range",
    )


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame",
        headers={"Cache-Control": "no-store, no-cache, must-revalidate"},
    )


if __name__ == "__main__":
    # Local-only development server. Do not expose this camera feed publicly.
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
