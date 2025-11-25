import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet

class Alien(Sprite):

    """Takes care of a few things that need to be managed for each individual alien"""

    def __init__(self, fleet:'AlienFleet', x: float, y: float):
        
        """This function sets up the intitial settings for the alien fleet and renames some classes"""

        super().__init__()

        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.fleet = fleet

        self.image = pygame.image.load(self.settings.alien_file)
        self.image = pygame.transform.scale(self.image, (self.settings.alien_w, self.settings.alien_h))

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.y = float(self.rect.y)
        self.x = float(self.rect.x)

    def update(self):

        """Updates the possition of the alien"""
        
        #if self.check_edges():
            #self.settings.fleet_direction *= (-1)
            #self.y += self.settings.fleet_drop_speed
        
        self.x += (self.settings.fleet_speed * self.fleet.fleet_direction)
        self.rect.x = self.x
        self.rect.y = self.y

    def check_edges(self):

        """Checks if this alien is touching the edge of the screen"""

        return (self.rect.right >= self.boundaries.right or self.rect.left <= self.boundaries.left)


    def draw_alien(self):
        
        """"Redraws the alien at its new position"""

        self.screen.blit(self.image, self.rect)