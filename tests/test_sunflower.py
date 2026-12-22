"""Test sunflower petal measurement and power harvesting."""

from tests.test_utils import goto, setup_config
from tfwr.common import East, North
from tfwr.sim import *


def test_sunflower_harvest():
    setup_config(32)

    # Plant sunflowers on every tile and record petal counts
    petal_coords = {}
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            if get_ground_type() == Grounds.Grassland:
                till()
            plant(Entities.Sunflower)
            petals = measure()
            if petals in petal_coords:
                petal_coords[petals].append((get_pos_x(), get_pos_y()))
            else:
                petal_coords[petals] = [(get_pos_x(), get_pos_y())]
            move(East)
        move(North)

    assert len(petal_coords) > 0

    # Wait for sunflowers to grow
    for _ in range(10):
        do_a_flip()

    # Harvest a max-petal sunflower and verify power is gained
    for i in range(15, 6, -1):
        assert len(petal_coords[i]) > 0
        for x, y in petal_coords[i]:
            goto((x, y))
            power_before = num_items(Items.Power)
            harvest()
            diff = abs(num_items(Items.Power) - power_before)
            # account for if we also went over the threshold to spend another power
            assert diff - 8 < 1e-9 or diff - 7 < 1e-9
