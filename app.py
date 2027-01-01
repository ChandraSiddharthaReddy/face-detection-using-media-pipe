from flask import Flask, Response, render_template
import cv2
import mediapipe as mp

app = Flask(__name__)

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils


def generate_frames():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        camera.release()
        raise RuntimeError("Webcam could not be opened. Check camera connection and permissions.")

    try:
        with mp_face_detection.FaceDetection(
            model_selection=0,
            min_detection_confidence=0.5
        ) as detector:
            while True:
                success, frame = camera.read()
                if not success:
                    break

                # MediaPipe expects RGB images.
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = detector.process(rgb_frame)

                face_count = 0
                if results.detections:
                    face_count = len(results.detections)
                    for detection in results.detections:
                        mp_drawing.draw_detection(frame, detection)

                cv2.putText(
                    frame, f"Faces detected: {face_count}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (80, 255, 180), 2
                )

                encoded, buffer = cv2.imencode(".jpg", frame)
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
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    # Local-only development server; camera frames are not uploaded elsewhere.
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
