import cv2
import numpy as np

def extract_frames(video_path, frame_rate=5):
    cap = cv2.VideoCapture(video_path)
    frames = []
    fps = cap.get(cv2.CAP_PROP_FPS)
    interval = max(int(fps // frame_rate), 1)
    count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if count % interval == 0:
            frame = cv2.resize(frame, (224, 224))
            frames.append(frame)
        count += 1
    cap.release()
    return np.array(frames)
