"""Window setup, drawing and the main game loop."""
import pygame

from .assets import Assets, load_assets
from .autopilot import auto_mode
from .car import PlayerCar
from .config import (
    FINISH_POSITION,
    FPS,
    PLAYER_MAX_VEL,
    PLAYER_ROTATION_VEL,
    PLAYER_START_ANGLE,
    WINDOW_TITLE,
)
from .controls import handle_player_input


def draw(win, images, player_car):
    for img, pos in images:
        win.blit(img, pos)
    player_car.draw(win)
    player_car.draw_sensors(win)
    pygame.display.update()


def handle_collisions(player_car):
    if player_car.collide(Assets.track_border_mask) is not None:
        player_car.bounce()

    finish_poi = player_car.collide(
        Assets.finish_mask, FINISH_POSITION[0], FINISH_POSITION[1]
    )
    if finish_poi is not None:
        if finish_poi[1] == 0:
            player_car.bounce()
        else:
            player_car.reset()


def run(auto=False):
    pygame.init()
    # Display must exist before convert()/mask work reliably; set a temp mode,
    # then resize to the track once assets are loaded.
    pygame.display.set_mode((1, 1))
    load_assets()

    width, height = Assets.track.get_width(), Assets.track.get_height()
    win = pygame.display.set_mode((width, height))
    pygame.display.set_caption(WINDOW_TITLE)

    clock = pygame.time.Clock()

    images = [
        (Assets.grass, (0, 0)),
        (Assets.track, (0, 0)),
        (Assets.finish, FINISH_POSITION),
        (Assets.track_mask_img, (0, 0)),
    ]
    player_car = PlayerCar(PLAYER_MAX_VEL, PLAYER_ROTATION_VEL, PLAYER_START_ANGLE)

    running = True
    while running:
        clock.tick(FPS)
        draw(win, images, player_car)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        if auto:
            auto_mode(player_car)
        else:
            handle_player_input(player_car)

        handle_collisions(player_car)

    pygame.quit()
