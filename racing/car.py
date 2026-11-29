"""Car physics, collision and sensors."""
import math

import pygame

from .assets import Assets
from .config import (
    ACCELERATION,
    PLAYER_START_POS,
    SENSOR_COLOR,
    SENSOR_MAX_RANGE,
    SENSOR_RAY_OFFSETS,
)
from .utils import blit_rotate_center


class AbstractCar:
    START_POS = (0, 0)

    def __init__(self, max_vel, rotation_vel, angle):
        self.img = Assets.red_car
        self.mask = pygame.mask.from_surface(self.img)
        self.max_vel = max_vel
        self.vel = 0
        self.rotation_vel = rotation_vel
        self.angle = angle
        self.start_angle = angle
        self.x, self.y = self.START_POS
        self.acceleration = ACCELERATION
        # One entry per configured sensor ray: (distance, (endpoint_x, endpoint_y))
        self.sensor_readings = [(0, (self.x, self.y))] * len(SENSOR_RAY_OFFSETS)

    # --- movement ----------------------------------------------------------
    def rotate(self, left=False, right=False):
        if left:
            self.angle += self.rotation_vel
        elif right:
            self.angle -= self.rotation_vel

    def move_forward(self):
        self.vel = min(self.vel + self.acceleration, self.max_vel)
        self.move()

    def move_backward(self):
        self.vel = max(self.vel - self.acceleration, -self.max_vel / 2)
        self.move()

    def move(self):
        radians = math.radians(self.angle)
        vertical = math.cos(radians) * self.vel
        horizontal = math.sin(radians) * self.vel
        self.y -= vertical
        self.x -= horizontal
        self._update_sensors()

    def reset(self):
        self.x, self.y = self.START_POS
        self.angle = self.start_angle
        self.vel = 0

    # --- geometry / collision ---------------------------------------------
    def get_center(self):
        return pygame.math.Vector2(
            self.x + self.img.get_width() / 2,
            self.y + self.img.get_height() / 2,
        )

    def collide(self, mask, x=0, y=0):
        """Return the point of intersection with `mask` or `None`."""
        offset = (int(self.x - x), int(self.y - y))
        return mask.overlap(self.mask, offset)

    # --- sensors -----------------------------------------------------------
    def _update_sensors(self):
        for i, offset in enumerate(SENSOR_RAY_OFFSETS):
            distance, endpoint = self.raycast_mask_distance(
                Assets.track_border_mask, offset
            )
            self.sensor_readings[i] = (distance, (endpoint.x, endpoint.y))

    def get_sensor_readings(self):
        """Return sensor data for each ray.

        Returns a list of tuples: (angle_offset, distance, (endpoint_x, endpoint_y))
        """
        return [
            (SENSOR_RAY_OFFSETS[i], dist, endpoint)
            for i, (dist, endpoint) in enumerate(self.sensor_readings)
        ]

    def raycast_mask_distance(self, target_mask, angle_offset=0):
        """Fire a ray from the car center to find the distance to `target_mask`.

        Returns `(distance, endpoint_vector)`.
        """
        ray_point_mask = pygame.mask.Mask((1, 1), fill=True)

        step_vector = pygame.math.Vector2()
        step_vector.from_polar((1, 270 - (self.angle + angle_offset)))

        start_pos = self.get_center()
        current_pos = pygame.math.Vector2(start_pos)

        for distance in range(SENSOR_MAX_RANGE):
            current_pos += step_vector
            offset_x = int(current_pos.x)
            offset_y = int(current_pos.y)
            if target_mask.overlap(ray_point_mask, (offset_x, offset_y)):
                return distance, current_pos

        max_pos = start_pos + (step_vector * SENSOR_MAX_RANGE)
        return SENSOR_MAX_RANGE, max_pos

    # --- drawing -----------------------------------------------------------
    def draw(self, win):
        blit_rotate_center(win, self.img, (self.x, self.y), self.angle)

    def draw_sensors(self, win):
        center = self.get_center()
        for _dist, endpoint in self.sensor_readings:
            pygame.draw.line(win, SENSOR_COLOR, center, endpoint, 2)


class PlayerCar(AbstractCar):
    START_POS = PLAYER_START_POS

    def reduce_speed(self):
        self.vel = max(self.vel - self.acceleration / 2, 0)
        self.move()

    def bounce(self):
        self.vel = -self.vel / 2
        self.move()
