# face-detection-using-media-pipe

PROJECT STRUCTURE
face-ai-website/
│
├── app.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css


PYTHON BACKEND

from flask import Flask, render_template, Response
import cv2

app = Flask(__name__)

# Load OpenCV's pre-trained face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)


def generate_frames():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Camera not found!")
        return

    while True:
        success, frame = camera.read()

        if not success:
            break

        # Convert image to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(40, 40)
        )

        # Draw face detection boxes
        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (80, 255, 180),
                2
            )

            cv2.putText(
                frame,
                "FACE DETECTED",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (80, 255, 180),
                2
            )

        # Display face count
        cv2.putText(
            frame,
            f"Faces: {len(faces)}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (80, 255, 180),
            2
        )

        # Convert frame to JPEG
        ret, buffer = cv2.imencode(".jpg", frame)

        if not ret:
            continue

        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes +
            b"\r\n"
        )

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
    app.run(debug=True)


COMPLETE FRONTEND

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>FACE.AI | Face Detection</title>

    <link rel="stylesheet"
          href="{{ url_for('static', filename='style.css') }}">
</head>

<body>

<!-- NAVIGATION -->
<header class="navbar">

    <div class="logo">
        FACE<span>.AI</span>
    </div>

    <nav>
        <a href="#home">Home</a>
        <a href="#detection">Detection</a>
        <a href="#about">About</a>
        <a href="#future">Future Scope</a>
    </nav>

    <div class="system-status">
        <span class="dot"></span>
        SYSTEM ONLINE
    </div>

</header>


<!-- HERO SECTION -->
<section class="hero" id="home">

    <div class="hero-content">

        <p class="small-title">
            AI VISION PROTOTYPE / 01
        </p>

        <h1>
            Face Detection
            <br>
            <span>Using MediaPipe</span>
        </h1>

        <p class="description">
            A real-time face detection website powered by
            computer vision technology. Detect human faces
            and visualize them through an intelligent
            AI-inspired interface.
        </p>

        <div class="buttons">

            <a href="#detection" class="btn primary">
                Start Detection ↗
            </a>

            <a href="#about" class="btn secondary">
                Learn More
            </a>

        </div>

    </div>


    <!-- PROJECT INFORMATION -->
    <div class="stats">

        <div class="stat">
            <h3>LIVE</h3>
            <p>Detection Status</p>
        </div>

        <div class="stat">
            <h3>REAL-TIME</h3>
            <p>Video Processing</p>
        </div>

        <div class="stat">
            <h3>LOCAL</h3>
            <p>Camera Processing</p>
        </div>

        <div class="stat">
            <h3>AI</h3>
            <p>Computer Vision</p>
        </div>

    </div>

</section>


<!-- DETECTION DASHBOARD -->
<section class="section" id="detection">

    <div class="section-heading">

        <p class="small-title">
            LIVE MODULE / 02
        </p>

        <h2>Detection Dashboard</h2>

    </div>


    <div class="camera-box">

        <div class="camera-header">

            <span>CAM_01 // FACE SCANNER</span>

            <span class="active">
                ● ACTIVE
            </span>

        </div>


        <div class="camera-screen">

            <img src="{{ url_for('video_feed') }}"
                 alt="Live face detection camera">

        </div>


        <div class="camera-footer">

            <span>AI FACE DETECTION</span>

            <span>LIVE VIDEO FEED</span>

        </div>

    </div>

    <p class="camera-info">
        Allow camera access and make sure your webcam
        is connected to your computer.
    </p>

</section>


<!-- ABOUT SECTION -->
<section class="section" id="about">

    <p class="small-title">
        PROJECT OVERVIEW / 03
    </p>

    <h2>Powered by Computer Vision</h2>

    <p class="about-description">

        Face detection is a computer vision technology
        that identifies human faces in images and videos.

        This project captures live video from a webcam,
        processes each frame, and identifies faces
        using a pre-trained detection model.

    </p>


    <div class="feature-grid">

        <div class="feature-card">

            <span>01 / REAL-TIME</span>

            <h3>Live Processing</h3>

            <p>
                Continuously analyzes camera frames
                and detects faces.
            </p>

        </div>


        <div class="feature-card">

            <span>02 / PRIVACY</span>

            <h3>Local Processing</h3>

            <p>
                Camera frames are processed on your
                computer without uploading them.
            </p>

        </div>


        <div class="feature-card">

            <span>03 / COMPUTER VISION</span>

            <h3>Face Detection</h3>

            <p>
                Identifies face regions and displays
                detection boxes.
            </p>

        </div>


        <div class="feature-card">

            <span>04 / APPLICATIONS</span>

            <h3>Smart Systems</h3>

            <p>
                Can be extended for attendance,
                security, and face-based applications.
            </p>

        </div>

    </div>


    <!-- TECHNOLOGIES -->
    <div class="technologies">

        <span>PYTHON</span>
        <span>FLASK</span>
        <span>OPENCV</span>
        <span>MEDIAPIPE</span>
        <span>COMPUTER VISION</span>

    </div>

</section>


<!-- FUTURE SCOPE -->
<section class="section" id="future">

    <p class="small-title">
        DEVELOPMENT ROADMAP / 04
    </p>

    <h2>Future Scope</h2>


    <div class="future-grid">

        <div>
            <span>01</span>
            <h3>AI Attendance</h3>
            <p>
                Develop a face-based attendance
                system with user consent.
            </p>
        </div>


        <div>
            <span>02</span>
            <h3>Smart Security</h3>
            <p>
                Use face detection in security
                and monitoring applications.
            </p>
        </div>


        <div>
            <span>03</span>
            <h3>Face Recognition</h3>
            <p>
                Extend the system to recognize
                enrolled users with consent.
            </p>
        </div>


        <div>
            <span>04</span>
            <h3>Liveness Detection</h3>
            <p>
                Explore techniques to distinguish
                live faces from photographs.
            </p>
        </div>

    </div>

</section>


<!-- CALL TO ACTION -->
<section class="cta">

    <p class="small-title">
        READY TO TEST?
    </p>

    <h2>
        Launch Your AI Vision System
    </h2>

    <a href="#detection" class="btn primary">
        Open Detection ↗
    </a>

</section>


<!-- FOOTER -->
<footer>

    <div class="logo">
        FACE<span>.AI</span>
    </div>

    <p>
        Face Detection Mini Project
    </p>

    <p>
        Python | Flask | OpenCV
    </p>

</footer>

</body>
</html>


WEBSITE DESIGN(STATIC/STYLE.CSS)

@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Space+Mono&display=swap');

:root {
    --background: #080b10;
    --panel: #101720;
    --border: #26323e;
    --green: #65f5b7;
    --white: #eaf1f6;
    --gray: #8a9aa8;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    background: var(--background);
    color: var(--white);
    font-family: 'Space Grotesk', sans-serif;
}


/* NAVIGATION */

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;

    padding: 25px 7%;

    border-bottom: 1px solid var(--border);

    position: sticky;
    top: 0;

    background: #080b10ee;
    z-index: 100;
}

.logo {
    font-size: 22px;
    font-weight: 700;
    letter-spacing: 2px;
}

.logo span {
    color: var(--green);
}

nav {
    display: flex;
    gap: 30px;
}

nav a {
    color: var(--gray);
    text-decoration: none;
    font-size: 13px;
}

nav a:hover {
    color: var(--green);
}

.system-status {
    color: var(--green);
    font-size: 11px;
    font-family: 'Space Mono', monospace;
}

.dot {
    display: inline-block;

    width: 8px;
    height: 8px;

    background: var(--green);
    border-radius: 50%;

    margin-right: 8px;
}


/* HERO */

.hero {
    padding: 110px 10% 70px;

    background:
        radial-gradient(
            ellipse at 80% 20%,
            #12352b55,
            transparent 45%
        );
}

.small-title {
    color: var(--green);

    font-size: 11px;
    letter-spacing: 2px;

    font-family: 'Space Mono', monospace;
}

h1 {
    font-size: clamp(48px, 7vw, 90px);

    line-height: 1.05;
    letter-spacing: -3px;

    margin: 30px 0;
}

h1 span {
    color: var(--green);
}

.description {
    max-width: 600px;

    color: var(--gray);

    font-size: 17px;
    line-height: 1.8;
}


/* BUTTONS */

.buttons {
    display: flex;
    gap: 15px;

    margin: 35px 0 70px;
}

.btn {
    display: inline-block;

    padding: 15px 24px;

    text-decoration: none;
    font-size: 13px;

    border-radius: 4px;
}

.primary {
    background: var(--green);
    color: #07120d;
}

.secondary {
    border: 1px solid var(--border);
    color: var(--white);
}

.btn:hover {
    transform: translateY(-3px);
    transition: 0.3s;
}


/* STATS */

.stats {
    display: grid;
    grid-template-columns: repeat(4, 1fr);

    border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border);

    padding: 25px 0;
}

.stat {
    padding: 10px 25px;

    border-right: 1px solid var(--border);
}

.stat:first-child {
    padding-left: 0;
}

.stat:last-child {
    border-right: none;
}

.stat h3 {
    color: var(--green);

    font-size: 20px;
    font-family: 'Space Mono', monospace;
}

.stat p {
    color: var(--gray);
    font-size: 12px;
    margin-top: 8px;
}


/* COMMON SECTIONS */

.section {
    padding: 90px 10%;

    border-top: 1px solid var(--border);
}

.section-heading {
    margin-bottom: 30px;
}

h2 {
    font-size: clamp(32px, 4vw, 52px);
    margin: 20px 0 30px;
}


/* CAMERA DASHBOARD */

.camera-box {
    background: var(--panel);
    border: 1px solid var(--border);

    padding: 15px;
}

.camera-header,
.camera-footer {
    display: flex;
    justify-content: space-between;

    padding: 12px;

    font-size: 11px;
    font-family: 'Space Mono', monospace;
}

.camera-header {
    color: var(--green);
}

.camera-footer {
    color: var(--gray);
}

.camera-screen {
    background: #030608;

    min-height: 300px;

    display: flex;
    justify-content: center;
    align-items: center;

    overflow: hidden;
}

.camera-screen img {
    width: 100%;
    max-height: 650px;

    object-fit: contain;
}

.active {
    color: var(--green);
}

.camera-info {
    color: var(--gray);

    font-size: 12px;
    margin-top: 15px;
    line-height: 1.7;
}


/* ABOUT */

.about-description {
    max-width: 750px;

    color: var(--gray);

    line-height: 1.8;
    font-size: 16px;
}

.feature-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);

    gap: 15px;

    margin: 40px 0;
}

.feature-card {
    background: var(--panel);

    border: 1px solid var(--border);

    padding: 25px;
}

.feature-card span {
    color: var(--green);

    font-size: 10px;
    font-family: 'Space Mono', monospace;
}

.feature-card h3 {
    margin: 30px 0 15px;
}

.feature-card p {
    color: var(--gray);

    font-size: 13px;
    line-height: 1.7;
}


/* TECHNOLOGIES */

.technologies {
    display: flex;
    flex-wrap: wrap;

    gap: 12px;
}

.technologies span {
    border: 1px solid var(--border);

    padding: 12px 16px;

    color: var(--gray);

    font-size: 10px;
    font-family: 'Space Mono', monospace;
}


/* FUTURE SCOPE */

.future-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);

    gap: 25px;
}

.future-grid div {
    border-top: 1px solid var(--green);
    padding-top: 20px;
}

.future-grid span {
    color: var(--green);
    font-size: 12px;
}

.future-grid h3 {
    margin: 20px 0 10px;
}

.future-grid p {
    color: var(--gray);

    font-size: 13px;
    line-height: 1.7;
}


/* CALL TO ACTION */

.cta {
    text-align: center;
    padding: 100px 20px;

    background:
        radial-gradient(
            ellipse at center,
            #14372c55,
            transparent 70%
        );
}

.cta h2 {
    margin: 25px 0 35px;
}


/* FOOTER */

footer {
    border-top: 1px solid var(--border);

    padding: 30px 7%;

    display: flex;
    justify-content: space-between;
    align-items: center;

    color: var(--gray);
    font-size: 12px;
}


/* RESPONSIVE DESIGN */

@media (max-width: 900px) {

    .feature-grid,
    .future-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .hero,
    .section {
        padding-left: 6%;
        padding-right: 6%;
    }

    nav {
        gap: 15px;
    }
}

@media (max-width: 600px) {

    .navbar {
        padding: 20px 5%;
    }

    nav {
        gap: 10px;
    }

    nav a {
        font-size: 10px;
    }

    .system-status {
        display: none;
    }

    .stats {
        grid-template-columns: repeat(2, 1fr);
        gap: 20px;
    }

    .stat:nth-child(2) {
        border-right: none;
    }

    .feature-grid,
    .future-grid {
        grid-template-columns: 1fr;
    }

    .buttons {
        flex-wrap: wrap;
    }

    footer {
        flex-direction: column;
        gap: 15px;
    }
}









