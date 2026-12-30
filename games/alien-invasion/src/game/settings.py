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
        # self.screen_modes = pygame.FULLSCREEN | pygame.RESIZABLE
        self.screen_modes = pygame.RESIZABLE

        # Ship design settings
        data = json.load(open("images/ship_data.json"))
        self.ship_design = data["ship"]
        self.ship_color = data["color"]