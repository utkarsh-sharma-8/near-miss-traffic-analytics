from collections import defaultdict

tracked_objects = defaultdict(
    lambda: {
        "class_id": None,
        "class_name": None,
        "history": []
    }
)


def update_tracked_objects(results, model):

    boxes = results[0].boxes

    if boxes.id is None:
        return tracked_objects

    for box, cls, track_id in zip(
        boxes.xywh,
        boxes.cls,
        boxes.id
    ):

        x, y, w, h = box

        center = (float(x), float(y))

        track_id = int(track_id)
        class_id = int(cls)
        class_name = model.names[class_id]

        tracked_objects[track_id]["class_id"] = class_id
        tracked_objects[track_id]["class_name"] = class_name

        tracked_objects[track_id]["history"].append(center)

        if len(tracked_objects[track_id]["history"]) > 30:
            tracked_objects[track_id]["history"].pop(0)

    return tracked_objects