import cv2
import os

video_path = r"Resources/Store 1/CAM 3 - entry.mp4"

os.makedirs("frames", exist_ok=True)

cap = cv2.VideoCapture(video_path)

frame_no = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_no += 1

    if frame_no % 500 == 0:
        cv2.imwrite(
            f"frames/frame_{frame_no}.jpg",
            frame
        )

cap.release()

print("Done")