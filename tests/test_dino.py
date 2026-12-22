"""Test dinosaur hat mechanics and collision movement."""

import tfwr.sim
from tests.test_utils import goto, setup_config
from tfwr.common import East, North, South, West
from tfwr.sim import *


def test_hat():
    setup_config(9)
    base_bones = num_items(Items.Bone)
    change_hat(Hats.Dinosaur_Hat)
    change_hat(Hats.Top_Hat)
    assert num_items(Items.Bone) == base_bones
    change_hat(Hats.Dinosaur_Hat)


def test_harvest():
    setup_config(8)
    change_hat(Hats.Dinosaur_Hat)
    base_bones = num_items(Items.Bone)
    tfwr.sim._farm.data["next apple coords"] = (1, 1)
    next_coords = measure()
    for i in range(3):
        goto(next_coords)
        tfwr.sim._farm.data["next apple coords"] = (i + 1, i + 1)
        next_coords = measure()
    move(East)
    change_hat(Hats.Top_Hat)
    assert num_items(Items.Bone) == base_bones + 32 * 3**2


def test_collision():
    setup_config(16)
    change_hat(Hats.Dinosaur_Hat)
    assert not can_move(West)
    assert not can_move(South)
    tfwr.sim._farm.data["next apple coords"] = (1, 0)
    move(East)
    for i in range(1, 13):
        tfwr.sim._farm.data["next apple coords"] = (1, i)
        move(North)
    assert not can_move(South)
    assert can_move(East)
    move(East)
    assert not can_move(West)
    assert can_move(East)
    move(East)
    assert can_move(South)
    move(South)
    assert not can_move(North)
    assert can_move(South)
    move(South)
    assert can_move(West)
    move(West)
    assert not can_move(East)
    assert can_move(North)
    move(North)
    assert not can_move(East)
    assert not can_move(South)
    assert not can_move(West)
    assert not can_move(North)
    for _ in range(5):
        move(South)
    for _ in range(5):
        move(East)
