import cv2 
from ultralytics import YOLO 
from config import (
    MODEL,
    INPUT_VIDEO,
    OUTPUT_VIDEO,
    CONFIDENCE,
    ROAD_USER_CLASSES
)

def main():
    model = YOLO(MODEL)
    cap = cv2.VideoCapture(INPUT_VIDEO)

    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open {INPUT_VIDEO}")

    success, frame = cap.read()
    if not success:
        raise RuntimeError("Could Not Read First Frame")
    print(frame.shape)

if __name__ =="__main__":
    main()