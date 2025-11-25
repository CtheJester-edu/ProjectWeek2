import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameStats():

    """Keeps track of ship limit and difficulty level."""

    def __init__(self, ship_limit):

        """Initializes the variables for ship limit and difficulty level."""

        self.ship_lives = ship_limit
        self.level = 1

