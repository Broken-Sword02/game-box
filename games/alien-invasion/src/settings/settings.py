import json

import pygame

class Settings:
    """A class to store all settings for Alien Invasion"""

    def __init__(self):
        """Initialize the game's settings."""

        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (40, 40, 50)
        self.screen_modes = pygame.RESIZABLE

        # Ship design settings
        data = json.load(open("images/ship_data.json"))
        self.ship_design = data["ship"]
        self.ship_color = data["color"]

        # Ship settings
        self.ship_speed = 1.5

        # Bullet settings
        self.bullet_speed = 2.0
        self.bullet_width = 2
        self.bullet_height = 15
        self.bullet_color = (220, 60, 60)
        self.bullets_allowed = 10