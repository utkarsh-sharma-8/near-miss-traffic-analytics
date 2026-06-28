MODEL = "yolo26n.pt"
INPUT_VIDEO = "data/input/traffic.mp4"
OUTPUT_VIDEO = "data/output/output.mp4"
CONFIDENCE =0.20
PROXIMITY_THRESHOLD = 150

#COCO Classes
ROAD_USER_CLASSES = [
    0, #person
    1, #bicycle
    2,#car
    3,#motorcycle
    5,#bus
    7,#truck 
]