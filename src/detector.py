from ultralytics import YOLO


def load_model(model_path):
    return YOLO(model_path)


def detect_and_track(model, frame, confidence, classes):
    return model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=confidence,
        classes=classes
    )