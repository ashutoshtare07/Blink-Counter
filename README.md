# Eye Blink Counter 



Real-time eye blink detection and counting from a live webcam feed, using
facial landmark tracking and the Eye Aspect Ratio (EAR) method.

---

## ✨ Features

- 🎥 Real-time blink detection on live webcam input
- 📐 EAR-based closure detection using MediaPipe Face Mesh (468 landmarks)
- 🧮 Consecutive-frame filtering to avoid false positives from single noisy frames
- 🖥️ Live on-screen blink count and EAR value overlay

---

Press `q` to quit. Total blink count is printed on exit.

---

## 🧠 How it works

1. **Face Mesh landmarks** — MediaPipe detects 468 facial landmarks per frame, including precise eye contour points.
2. **Eye Aspect Ratio (EAR)** — computed as the ratio of vertical eye distances to horizontal eye distance. Open eyes give a higher EAR (~0.25–0.35); closed eyes drop sharply (~0.1–0.15).
3. **Blink counting** — when EAR falls below a threshold for a minimum number of consecutive frames, it's registered as one blink.

---

## 👨‍💻 Author

**Ashutosh Tare**
Computer Vision Engineer · Data Science Enthusiast
