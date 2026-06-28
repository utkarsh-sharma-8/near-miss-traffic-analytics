import cv2

from logger import logger

from config import (
    MODEL,
    INPUT_VIDEO,
    OUTPUT_VIDEO,
    CONFIDENCE,
    ROAD_USER_CLASSES,
    PROXIMITY_THRESHOLD
)

from detector import (
    load_model,
    detect_and_track,
)

from video import (
    open_video,
    get_video_properties,
    create_video_writer,
)

from visualization import draw_frame

from tracker_utils import update_tracked_objects

from proximity import find_interacting_pairs

from risk import calculate_risk

from near_miss import detect_near_misses


def main():

    # Load YOLO model
    model = load_model(MODEL)

    # Open input video
    cap = open_video(INPUT_VIDEO)

    # Read video properties
    width, height, fps = get_video_properties(cap)

    print(f"Width  : {width}")
    print(f"Height : {height}")
    print(f"FPS    : {fps}")

    # Create output writer
    writer = create_video_writer(
        OUTPUT_VIDEO,
        width,
        height,
        fps,
    )

    while True:

        success, frame = cap.read()

        if not success:
            print("Video Processing Complete.")
            break

        # -----------------------------
        # Stage 1 : Detection + Tracking
        # -----------------------------
        results = detect_and_track(
            model,
            frame,
            CONFIDENCE,
            ROAD_USER_CLASSES,
        )

        # -----------------------------
        # Stage 2 : Update tracked objects
        # -----------------------------
        tracked_objects = update_tracked_objects(
            results,
            model
        )

        # -----------------------------
        # Stage 3 : Proximity Detection
        # -----------------------------
        pairs = find_interacting_pairs(
            tracked_objects,
            PROXIMITY_THRESHOLD
        )

        # -----------------------------
        # Stage 4 : Risk Analysis
        # -----------------------------
        risk_objects = []

        for pair in pairs:

            risk = calculate_risk(pair)

            risk_objects.append(risk)

        # -----------------------------
        # Stage 5 : Near Miss Detection
        # -----------------------------
        events, near_miss_count, alert_timer = detect_near_misses(
            risk_objects
        )

        # -----------------------------
        # Optional Debug Output
        # -----------------------------
        for risk in risk_objects:

            pair = risk["pair"]

            logger.info(
            f"{pair['class1']} ({pair['id1']}) "
            f"<-> "
            f"{pair['class2']} ({pair['id2']})"
            )

            logger.info(
                f"Distance : {pair['distance']:.2f}px"
            )

            logger.info(
                f"Risk : {risk['score']} ({risk['level']})"
            )

            logger.info("--------------------------------")

        # -----------------------------
        # Stage 6 : Visualization
        # -----------------------------
        annotated = draw_frame(
            results,
            risk_objects,
            events,
            near_miss_count,
            alert_timer
        )

        cv2.imshow(
            "Near Miss Traffic Analytics",
            annotated
        )

        writer.write(annotated)

        # Quit on pressing Q
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # Cleanup
    cap.release()
    writer.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()