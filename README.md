# Self-Driving Car

A 2D top-down racing game built with Pygame. You can drive the car yourself, or switch on **auto mode** and let a rule-based autopilot steer it around the track using simulated distance sensors.

## Features

- Top-down car physics: acceleration, braking, reversing and rotation
- Pixel-perfect collision with the track border (the car bounces off walls)
- Finish line detection (crossing it resets the car to the start)
- Three raycast sensors (left 45°, front, right 45°) drawn as red lines
- **Auto mode:** a rule-based driver that reads the sensors and steers away from walls

## Requirements

- Python 3.10+ (tested on Python 3.14)
- [pygame-ce](https://pyga.me/) (Pygame Community Edition)

> **Why pygame-ce and not pygame?** There is no prebuilt `pygame` package for recent Python versions such as 3.14, so pip builds it from source, often without image support. Loading the images then fails with `pygame.error: File is not a Windows BMP file`. `pygame-ce` is a drop-in replacement with prebuilt packages. The code still uses `import pygame`.

## Setup

```bash
cd self_driving_car

# create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# install dependencies
pip install -r requirements.txt
```

If you already have the original `pygame` installed in the environment, remove it first, because the two packages conflict:

```bash
pip uninstall pygame
pip install -r requirements.txt
```

## Running

```bash
python main.py               # manual mode: you drive
python main.py --auto true   # auto mode: the autopilot drives
```

### Manual controls

| Key | Action |
|-----|--------|
| `W` | Accelerate forward |
| `S` | Brake / reverse |
| `A` | Turn left |
| `D` | Turn right |

When neither `W` nor `S` is pressed, the car slows down on its own. Close the window to quit.

## How it works

### Sensors

The car casts three rays from its centre at angle offsets of `-45°`, `0°` and `+45°` from its heading (set in `SENSOR_RAY_OFFSETS` in `config.py`). Each ray moves forward one pixel at a time until it hits the track-border mask or reaches `SENSOR_MAX_RANGE` (800 px). The result for each ray is a distance in pixels plus an endpoint, which is drawn as a red line.

Sensor readings are stored in `car.sensor_readings` in this order:

| Index | Ray   | Meaning                       |
|-------|-------|-------------------------------|
| 0     | -45°  | distance to the wall on the right |
| 1     | 0°    | distance to the wall straight ahead |
| 2     | +45°  | distance to the wall on the left |

### Auto mode

With `--auto true`, each frame the autopilot (`racing/autopilot.py`) does three things:

1. **Reads the state:** `get_state()` turns the sensor readings into `{"left", "front", "right"}` distances.
2. **Chooses an action:** `choose_action()` applies these rules:
   - If the wall ahead is closer than `FRONT_THRESHOLD` (60 px):
     - if the right side is also close (< `SIDE_THRESHOLD`, 53 px), turn **left**
     - otherwise, if the left side is close, turn **right**
   - Otherwise, if the right side is close and closer than the left, turn **left**
   - Otherwise, if the left side is close and closer than the right, turn **right**
   - In every other case, go **forward**
3. **Executes the action:** `execute_action()` rotates the car (when turning) and accelerates. The chosen action is printed to the terminal.

You can change how the autopilot drives by editing `FRONT_THRESHOLD` and `SIDE_THRESHOLD` in `racing/config.py`.

### Collisions

- **Track border:** if the car's mask overlaps the border mask, its velocity is reversed and halved (a bounce).
- **Finish line:** if the car touches the top edge of the finish-line image, it bounces off, so the line can't be crossed backwards. Any other contact counts as finishing and resets the car to the start position.

## Project structure

```
self_driving_car/
├── main.py              # entry point: parses --auto and starts the game
├── requirements.txt
├── imgs/                # track, track mask, grass, car and finish-line images
└── racing/
    ├── config.py        # all tunable constants (FPS, speeds, sensors, thresholds)
    ├── utils.py         # image helpers: scale_image, blit_rotate_center
    ├── assets.py        # loads images and builds collision masks
    ├── car.py           # AbstractCar / PlayerCar: movement, collision, raycast sensors
    ├── autopilot.py     # rule-based self-driving logic (auto mode)
    ├── controls.py      # keyboard input for manual mode
    └── game.py          # window setup, drawing, collision handling, main loop
```

## Configuration

All tunable values are in [`racing/config.py`](racing/config.py):

| Constant | Default | Description |
|----------|---------|-------------|
| `FPS` | `60` | Frames per second |
| `TRACK_SCALE` / `CAR_SCALE` | `0.75` / `0.55` | Image scaling factors |
| `PLAYER_MAX_VEL` | `6` | Top speed |
| `PLAYER_ROTATION_VEL` | `4` | Turning speed (degrees per frame) |
| `ACCELERATION` | `0.1` | Speed gained per frame while accelerating |
| `PLAYER_START_POS` / `PLAYER_START_ANGLE` | `(330, 635)` / `90` | Start position and heading |
| `SENSOR_RAY_OFFSETS` | `(-45, 0, 45)` | Sensor ray angles relative to the car's heading |
| `SENSOR_MAX_RANGE` | `800` | Maximum sensor distance (px) |
| `FRONT_THRESHOLD` | `60` | Autopilot: front distance that triggers a turn |
| `SIDE_THRESHOLD` | `53` | Autopilot: side distance considered "too close" |

> If you add or remove sensor rays, update the index lookups in `autopilot.py` and `controls.py`, which assume exactly three rays.

## Troubleshooting

- **`File is not a Windows BMP file`:** you have the original `pygame` without image support. Switch to `pygame-ce` (see [Requirements](#requirements)).
- **`No file 'Track-mask.png' found`:** the track-border mask image is missing from `imgs/`. Sensors and collisions depend on it, and it must be a PNG with transparency.
- **Can't move the window on a tiling window manager (Hyprland, i3, sway):** make the window float first (on Omarchy/Hyprland, `Super + T`), then drag it with `Super + left-click`.
