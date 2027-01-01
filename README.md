# Face Detection Using MediaPipe

A local real-time webcam face-detection website built with **Python, Flask, OpenCV and MediaPipe**. MediaPipe detects face locations in camera frames; this project does not perform face recognition or identify people.

## Features

- Live webcam feed in a browser.
- MediaPipe Face Detection on each captured frame.
- Detection annotations and a face count overlay.
- Flask serves the dashboard and video stream.
- Camera frames are processed locally by the Python application; this project does not upload or store them.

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

- Python 3.10 or 3.11 recommended.
- A connected webcam.
- Windows, macOS or Linux.

The pinned MediaPipe dependency is `0.10.21`. Use a supported Python version and a compatible 64-bit environment.

## Setup and run

Open a terminal in the project folder.

1. Create a virtual environment:

   **Windows**
   ```bash
   py -3.11 -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Start the Flask application:

   ```bash
   python app.py
   ```

4. Open **http://127.0.0.1:5000** in your browser. Keep the terminal running while using the camera.

## Camera troubleshooting

- Close other apps that may be using the webcam.
- Check operating-system camera privacy permissions for Python or your terminal.
- Make sure the webcam is connected.
- If camera index 0 is not the correct device, change `cv2.VideoCapture(0)` in `app.py` to another available index, such as `1`.
- If installation fails, verify that the active Python version and operating system architecture are supported by the pinned MediaPipe release.

## How it works

1. OpenCV reads frames from the local webcam.
2. Each BGR frame is converted to RGB for MediaPipe.
3. MediaPipe Face Detection returns face detections.
4. OpenCV/MediaPipe draws annotations and a face count.
5. Flask streams the processed frames to the dashboard as an MJPEG feed.

## Privacy and limitations

The development server binds to `127.0.0.1`, so it is intended for local use on the same computer. The code does not save camera frames or send them to a remote service. Face detection only locates faces; it is not identity recognition, attendance verification, or a security system. Detection quality can vary with lighting, camera quality, pose and occlusion.

## Technologies

- Python
- Flask
- OpenCV
- MediaPipe Face Detection
- HTML and CSS
