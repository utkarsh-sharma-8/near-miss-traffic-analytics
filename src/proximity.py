import math

VEHICLE_CLASSES = {
    "car",
    "bus",
    "truck",
    "motorcycle",
    "bicycle"
}


def calculate_distance(point1, point2):

    x1, y1 = point1
    x2, y2 = point2

    return math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )


def find_interacting_pairs(
    tracked_objects,
    threshold
):

    interacting_pairs = []

    ids = list(tracked_objects.keys())

    for i in range(len(ids)):

        for j in range(i + 1, len(ids)):

            obj1 = tracked_objects[ids[i]]
            obj2 = tracked_objects[ids[j]]

            class1 = obj1["class_name"]
            class2 = obj2["class_name"]

            if (
                class1 not in VEHICLE_CLASSES
                and
                class2 not in VEHICLE_CLASSES
            ):
                continue

            center1 = obj1["history"][-1]
            center2 = obj2["history"][-1]

            distance = calculate_distance(
                center1,
                center2
            )

            if distance < threshold:

                interacting_pairs.append({

                    "id1": ids[i],
                    "id2": ids[j],

                    "class1": class1,
                    "class2": class2,

                    "distance": distance,

                    "object1": obj1,
                    "object2": obj2
                })

    return interacting_pairs