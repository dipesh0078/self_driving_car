"""Configuration constants for the game."""
from pathlib import Path

# Image folder, resolved from this file so the game runs from any directory.
IMG_DIR = Path(__file__).resolve().parent.parent / "imgs"

# Display
FPS = 60
WINDOW_TITLE = "RACING GAME"
TRACK_SCALE = 0.75
CAR_SCALE = 0.55

# Finish line
FINISH_ROTATION = 80
FINISH_POSITION = (360, 615)

# Player physics
PLAYER_MAX_VEL = 6
PLAYER_ROTATION_VEL = 4
PLAYER_START_POS = (330, 635)
PLAYER_START_ANGLE = 90
ACCELERATION = 0.1

# Sensor / raycasting
SENSOR_MAX_RANGE = 800
# Angle offsets (degrees) applied to the car heading for each sensor ray.
# 0 = straight ahead. Add more offsets to widen the field of view.
SENSOR_RAY_OFFSETS = (-45, 0, 45)
SENSOR_COLOR = (255, 0, 0)

# Autopilot thresholds (distance in pixels)
FRONT_THRESHOLD = 60
SIDE_THRESHOLD = 53
