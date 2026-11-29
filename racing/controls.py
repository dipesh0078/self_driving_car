"""Keyboard control for manual driving (W/A/S/D)."""
import pygame


def handle_player_input(player_car):
    keys = pygame.key.get_pressed()
    moved = False

    if keys[pygame.K_a]:
        player_car.rotate(left=True)
    if keys[pygame.K_d]:
        player_car.rotate(right=True)
    if keys[pygame.K_w]:
        moved = True
        player_car.move_forward()
    if keys[pygame.K_s]:
        moved = True
        player_car.move_backward()

    if not moved:
        player_car.reduce_speed()

    right = player_car.sensor_readings[0][0]
    straight = player_car.sensor_readings[1][0]
    left = player_car.sensor_readings[2][0]
    print(f"right:{right},Straight:{straight},Left:{left}")
    print(player_car.sensor_readings)
