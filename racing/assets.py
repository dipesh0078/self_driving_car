"""Game images and collision masks (populated by load_assets after display init)."""
import pygame

from .config import CAR_SCALE, FINISH_ROTATION, IMG_DIR, TRACK_SCALE
from .utils import scale_image


class Assets:
    grass = None
    track = None
    track_mask_img = None
    track_border_mask = None
    finish = None
    finish_mask = None
    red_car = None


def _load(name):
    return pygame.image.load(str(IMG_DIR / name))


def load_assets():
    Assets.grass = scale_image(_load("grass.png"), 1)
    Assets.track = scale_image(_load("track.png"), TRACK_SCALE)
    Assets.track_mask_img = scale_image(_load("Track-mask.png"), TRACK_SCALE)
    Assets.track_border_mask = pygame.mask.from_surface(Assets.track_mask_img)

    Assets.finish = pygame.transform.rotate(_load("finish.png"), FINISH_ROTATION)
    Assets.finish_mask = pygame.mask.from_surface(Assets.finish)

    Assets.red_car = scale_image(_load("red-car.png"), CAR_SCALE)
