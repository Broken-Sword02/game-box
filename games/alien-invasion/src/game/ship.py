import pygame

from game.settings import Settings

class ShipDesign:
    """A class to manage the design and color of ship."""

    def __init__(self):
        """Initialize the ship design and size"""
        self.design = Settings()
        self.ship_design = self.design.ship_design
        self.ship_color = self.design.ship_color

    def design_to_image(self):
        """Converting json design to pygame image."""
        image = pygame.Surface((len(self.ship_design[0]), 
                               len(self.ship_design)),
                                pygame.SRCALPHA)

        for y, row in enumerate(self.ship_design):
            for x, chr in enumerate(row):
                if chr in self.ship_color:
                    image.set_at((x, y), self.ship_color[chr])
        
        return pygame.transform.scale_by(image, self.scale)

class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        self.screen = ai_game.screen
        self.design = ShipDesign()
        self.reposition()

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    def reposition(self):
        """Put the ship at bottom center of the screen."""
        self.screen_rect = self.screen.get_rect()

        self.design.scale = max(1, self.screen_rect.height // 150)
        self.image = self.design.design_to_image()
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)

        self.rect.midbottom = (self.screen_rect.centerx, 
                               self.screen_rect.bottom - 20)