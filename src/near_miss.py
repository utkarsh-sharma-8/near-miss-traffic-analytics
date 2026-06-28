from collections import defaultdict

from yaml import events

FRAME_THRESHOLD = 15
COOLDOWN_FRAMES = 60
ALERT_DURATION = 30

alert_timer = 0
risk_counter = defaultdict(int)
cooldown_counter = defaultdict(int)
near_miss_count = 0


def detect_near_misses(risk_objects):

    global near_miss_count

    events = []

    # Reduce cooldown timers every frame
    for key in list(cooldown_counter.keys()):

        if cooldown_counter[key] > 0:
            cooldown_counter[key] -= 1

    for risk in risk_objects:

        pair = risk["pair"]

        id1 = pair["id1"]
        id2 = pair["id2"]

        pair_key = tuple(sorted((id1, id2)))

        if risk["level"] == "HIGH":

            risk_counter[pair_key] += 1

        else:

            risk_counter[pair_key] = 0

        if (
            risk_counter[pair_key] >= FRAME_THRESHOLD
            and
            cooldown_counter[pair_key] == 0
        ):

            near_miss_count += 1

            global alert_timer

            alert_timer = ALERT_DURATION

            cooldown_counter[pair_key] = COOLDOWN_FRAMES

            events.append({

                "pair": pair,

                "risk": risk,

                "event": "NEAR MISS"

            })

            risk_counter[pair_key] = 0

        if alert_timer > 0:
            alert_timer -= 1

        return events, near_miss_count, alert_timer