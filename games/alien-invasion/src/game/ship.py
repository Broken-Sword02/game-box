import pygame

from game.settings import Settings

class ShipDesign:
    """A class to manage the design and color of ship."""

    def __init__(self):
        """Initialize the ship design and size"""
        self.settings = Settings()
        self.ship_design = self.settings.ship_design
        self.ship_color = self.settings.ship_color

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
        self.screen_rect = ai_game.screen.get_rect()
        self.design = ShipDesign()
        self.settings = Settings()
        self.reposition()

        # Movement flag; start with a ship that's not moving.
        self.moving = {"x": 0, "y": 0}

    def update(self):
        """Update the ship's position based on the movement flag."""
        speed = self.settings.ship_speed

        # Updating the ship's x value, not the rect.
        if self.moving["x"] != 0 and self.moving["y"] != 0:
            speed /= 2**0.5
            self.x += self.moving["x"] * speed
            self.y += self.moving["y"] * speed
        elif self.moving["x"] != 0:
            self.x += self.moving["x"] * speed
        elif self.moving["y"] != 0:
            self.y += self.moving["y"] * speed

        self.x = max(0, min(self.x, 
                            self.screen_rect.width - self.rect.width))
        self.y = max(0, min(self.y, 
                            self.screen_rect.height - self.rect.height))

        # Update rect object from self.x and self.y
        self.rect.x, self.rect.y = self.x, self.y

    def reposition(self):
        """Scale the ship and keep its relative position on the screen."""
        old_rect = getattr(self, "rect", None)
        old_screen_rect = self.screen_rect

        self.screen_rect = self.screen.get_rect()

        self.design.scale = max(1, self.screen_rect.height // 150)
        self.image = self.design.design_to_image()
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)

        if old_rect:
            self.rect.center = (
                round((old_rect.centerx / old_screen_rect.width) * 
                      self.screen_rect.width),
                round((old_rect.centery / old_screen_rect.height) * 
                      self.screen_rect.height)
            )
        else:
            self.rect.center = (self.screen_rect.centerx, 
                        self.screen_rect.bottom - self.rect.height//2 - 10)

        # Store a float for the ship's exact position.
        self.x, self.y = float(self.rect.x), float(self.rect.y)

        
    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)