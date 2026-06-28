import cv2


GREEN = (0, 255, 0)
YELLOW = (0, 255, 255)
RED = (0, 0, 255)
WHITE = (255, 255, 255)


def draw_frame(
    results,
    risk_objects,
    events,
    near_miss_count,
    alert_timer
):

    frame = results[0].orig_img.copy()
    height, width = frame.shape[:2]

    boxes = results[0].boxes

    event_pairs = set()

    for event in events:

        pair = event["pair"]

        event_pairs.add(
            tuple(sorted((pair["id1"], pair["id2"])))
        )

    interaction_pairs = set()

    for risk in risk_objects:

        pair = risk["pair"]

        interaction_pairs.add(
            tuple(sorted((pair["id1"], pair["id2"])))
        )

    for box, cls, track_id in zip(
        boxes.xyxy,
        boxes.cls,
        boxes.id
    ):

        x1, y1, x2, y2 = map(int, box)

        track_id = int(track_id)

        class_name = results[0].names[int(cls)]

        color = GREEN

        for pair in interaction_pairs:

            if track_id in pair:
                color = YELLOW

        for pair in event_pairs:

            if track_id in pair:
                color = RED

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            color,
            2
        )

        cv2.putText(
            frame,
            f"{class_name} {track_id}",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    # Draw interaction lines

    for risk in risk_objects:

        pair = risk["pair"]

        p1 = pair["object1"]["history"][-1]
        p2 = pair["object2"]["history"][-1]

        pt1 = (int(p1[0]), int(p1[1]))
        pt2 = (int(p2[0]), int(p2[1]))

        color = YELLOW

        pair_key = tuple(
            sorted((pair["id1"], pair["id2"]))
        )

        if pair_key in event_pairs:
            color = RED

        cv2.line(
            frame,
            pt1,
            pt2,
            color,
            2
        )

        mid = (
            (pt1[0] + pt2[0]) // 2,
            (pt1[1] + pt2[1]) // 2
        )

        cv2.putText(
            frame,
            f"{risk['score']}",
            mid,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    # Dashboard

    cv2.rectangle(
        frame,
        (10, 10),
        (330, 150),
        (40, 40, 40),
        -1
    )

    cv2.putText(
        frame,
        "Near-Miss Traffic Analytics",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        WHITE,
        2
    )

    cv2.putText(
        frame,
        f"Near Misses : {near_miss_count}",
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        WHITE,
        2
    )

    cv2.putText(
        frame,
        f"Objects : {len(boxes)}",
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        WHITE,
        2
    )

    if len(risk_objects):

        highest = max(
            risk_objects,
            key=lambda r: r["score"]
        )

        text = f"Highest Risk : {highest['level']} ({highest['score']})"

    else:

        text = "Highest Risk : LOW"

    cv2.putText(
        frame,
        text,
        (20, 140),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        WHITE,
        2
    )
    # -----------------------------
    # Flashing Near-Miss Alert
    # -----------------------------
    if alert_timer > 0:

        # Flash every 5 frames
        if (alert_timer // 5) % 2 == 0:

            cv2.putText(
                frame,
                "⚠ NEAR-MISS DETECTED",
                (width // 2 - 280, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 0, 255),
                4
        )
    return frame