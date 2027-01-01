# Face Detection Using MediaPipe — Enhanced Build

A local real-time webcam face-detection dashboard built with Python, Flask, OpenCV and MediaPipe. It detects face locations; it does not identify people.

## Enhanced features

- Live smoothed FPS estimate and face count overlay.
- Face bounding boxes with per-detection confidence scores.
- Configurable camera index and capture resolution.
- Configurable detection confidence and short-/full-range model selection.
- Small camera buffer to help reduce latency on slower machines.
- Local-only Flask server bound to 127.0.0.1.

## Project structure

```text
face-detection-using-media-pipe/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Requirements

- Python 3.10 or 3.11 recommended for the pinned MediaPipe version.
- 64-bit Python and a webcam.
- Windows, macOS or Linux.

## Setup and run

Windows PowerShell (from the project folder):

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in the same computer's browser. Keep the terminal running.

## Tune the camera

Default settings are 640×480, confidence 0.60, and the short-range model (best when faces are within about 2 metres).

PowerShell examples (set these before running `python app.py`):

```powershell
$env:CAMERA_WIDTH="640"
$env:CAMERA_HEIGHT="480"
$env:FACE_CONFIDENCE="0.60"
$env:MODEL_SELECTION="0"
$env:CAMERA_INDEX="0"
python app.py
```

- `CAMERA_INDEX`: webcam index, usually 0.
- `CAMERA_WIDTH` and `CAMERA_HEIGHT`: requested capture resolution. Lower resolutions often improve FPS; higher resolutions may help with small/distant faces but need more processing.
- `FACE_CONFIDENCE`: value from 0.0 to 1.0. Raising it can reduce false positives but may miss more faces. It does not guarantee higher real-world accuracy.
- `MODEL_SELECTION`: 0 for short range (faces within about 2 m); 1 for full range (faces within about 5 m). Choose based on camera distance.

## Performance notes

The FPS displayed is a smoothed estimate of the server-side frame processing/encoding loop, not a guaranteed browser display rate. Actual FPS depends on CPU, webcam, lighting, resolution and browser/network overhead. Start at 640×480; if the video is slow, try 480×360. If faces are small or far away, test a higher resolution and the full-range model, then compare both detection quality and FPS.

## How it works

1. OpenCV captures frames from the local webcam.
2. Frames are converted from BGR to RGB for MediaPipe.
3. MediaPipe Face Detection returns face boxes and confidence scores.
4. OpenCV draws boxes, scores, face count and FPS.
5. Flask streams processed JPEG frames to the local dashboard.

## Privacy and limitations

The app binds to 127.0.0.1 and is intended for local use. The code does not save camera frames or intentionally upload them to a remote service. Detection quality can vary with lighting, camera quality, distance, pose and occlusion. This is a learning/demo project, not a security or identity-verification system.

## Dependencies

See `requirements.txt`.
