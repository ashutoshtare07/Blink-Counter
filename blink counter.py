import cv2

EYES_CLOSED_FRAMES_THRESHOLD = 2   
MIN_NEIGHBORS_EYES = 8             


def main():
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    eye_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_eye.xml"
    )

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: could not open webcam.")
        return

    blink_count = 0
    closed_frames = 0
    eyes_were_open = True

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)  
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        if len(faces) > 0:
            
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 1)

            
            roi_gray = gray[y:y + h // 2, x:x + w]
            roi_color = frame[y:y + h // 2, x:x + w]

            eyes = eye_cascade.detectMultiScale(
                roi_gray, scaleFactor=1.1, minNeighbors=MIN_NEIGHBORS_EYES
            )

            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 1)

            eyes_detected = len(eyes) >= 2  
            if not eyes_detected:
                closed_frames += 1
            else:
                closed_frames = 0

           
            if eyes_detected and not eyes_were_open:
                blink_count += 1

            eyes_were_open = eyes_detected

            status = "Eyes Open" if eyes_detected else "Eyes Closed"
            color = (0, 255, 0) if eyes_detected else (0, 0, 255)
            cv2.putText(frame, status, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        else:
            cv2.putText(frame, "No face detected", (20, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        cv2.putText(frame, f"Blinks: {blink_count}", (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)

        cv2.imshow("Eye Blink Counter (Haar Cascade)", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print(f"Total blinks detected: {blink_count}")


if __name__ == "__main__":
    main()