import cv2 
from numpy import rint
from sympy import fps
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
    
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps=cap.get(cv2.CAP_PROP_FPS)

    print(f"Width  : {width}")
    print(f"Height : {height}") 
    print(f"FPS    : {fps}")
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    
    writer  =cv2.VideoWriter(
        OUTPUT_VIDEO,
        fourcc,
        fps,
        (width, height)
    )
    while True:
        success, frame = cap.read()

        if not success:
            print("Video Processing Complete.")
            break
        results = model(
            frame,conf=CONFIDENCE,classes = ROAD_USER_CLASSES
        )
        annotated = results[0].plot()
        cv2.imshow("Detection", annotated)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
        writer.write(annotated)
    cap.release()
    writer.release()
    cv2.destroyAllWindows()
    # annotated = results[0].plot()
    # this helps to show image as output the frame 
    # cv2.imshow("Detection", annotated)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()
if __name__ =="__main__":
    main()