import math


def distance_score(distance):
    """
    Score based on proximity.
    Maximum: 40
    """

    if distance < 50:
        return 40

    if distance < 100:
        return 25

    if distance < 150:
        return 10

    return 0


def object_type_score(class1, class2):
    """
    Score based on object types.
    Maximum: 30
    """

    pair = {class1, class2}

    if pair == {"car", "person"}:
        return 30

    if pair == {"truck", "person"}:
        return 30

    if pair == {"bus", "person"}:
        return 30

    if pair == {"car", "bicycle"}:
        return 25

    if pair == {"car", "motorcycle"}:
        return 25

    if pair == {"car"}:
        return 15

    return 10


def motion_score(pair):
    """
    Motion score based on whether
    the distance between two objects
    is decreasing.

    Maximum: 30
    """

    history1 = pair["object1"]["history"]
    history2 = pair["object2"]["history"]

    if len(history1) < 2 or len(history2) < 2:
        return 0

    prev1 = history1[-2]
    prev2 = history2[-2]

    curr1 = history1[-1]
    curr2 = history2[-1]

    previous_distance = math.dist(prev1, prev2)
    current_distance = math.dist(curr1, curr2)

    closing_speed = previous_distance - current_distance

    if closing_speed > 10:
        return 30

    if closing_speed > 5:
        return 20

    if closing_speed > 0:
        return 10

    return 0


def classify_risk(score):

    if score >= 70:
        return "HIGH"

    if score >= 40:
        return "MEDIUM"

    return "LOW"


def calculate_risk(pair):

    d_score = distance_score(pair["distance"])

    o_score = object_type_score(
        pair["class1"],
        pair["class2"]
    )

    m_score = motion_score(pair)

    total_score = d_score + o_score + m_score

    return {

        "pair": pair,

        "distance_score": d_score,

        "object_score": o_score,

        "motion_score": m_score,

        "score": total_score,

        "level": classify_risk(total_score)
    }