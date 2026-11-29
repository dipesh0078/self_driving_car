"""Rule-based self-driving logic: read sensors, pick an action, apply it."""
from .config import FRONT_THRESHOLD, SIDE_THRESHOLD


def get_state(player_car):
    readings = player_car.sensor_readings
    return {
        "right": readings[0][0],
        "front": readings[1][0],
        "left": readings[2][0],
    }


def choose_action(player_car):
    state = get_state(player_car)
    if state["front"] < FRONT_THRESHOLD:
        if state["right"] < SIDE_THRESHOLD:
            return "left"
        elif state["left"] < SIDE_THRESHOLD:
            return "right"
    elif state["right"] < SIDE_THRESHOLD and state["right"] < state["left"]:
        return "left"
    elif state["left"] < SIDE_THRESHOLD and state["left"] < state["right"]:
        return "right"

    return "forward"


def execute_action(move, player_car):
    def move_left():
        player_car.rotate(left=True)
        player_car.move_forward()
        print("Left")

    def move_right():
        player_car.rotate(right=True)
        player_car.move_forward()
        print("Right")

    def move_forward():
        player_car.move_forward()
        print("Forward")

    def reduce_speed():
        player_car.reduce_speed()

    actions = {
        "left": move_left,
        "right": move_right,
        "forward": move_forward,
        "reduce": reduce_speed,
    }

    action = actions.get(move)
    if action:
        action()


def auto_mode(player_car):
    move = choose_action(player_car)
    execute_action(move, player_car)
