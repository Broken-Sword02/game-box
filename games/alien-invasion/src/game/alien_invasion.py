import sys

import pygame

from game.settings import Settings
from game.ship import Ship

class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()

        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.fullscreen = False
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height),
            self.settings.screen_modes)
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self.ship.update()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.VIDEORESIZE:
                self.ship.reposition()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_event(event)             
            elif event.type == pygame.KEYUP:
                self._check_keyup_event(event)

    def _check_keyup_event(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving["x"] -= 1
        elif event.key == pygame.K_LEFT:
            self.ship.moving["x"] += 1
        elif event.key == pygame.K_UP:
            self.ship.moving["y"] += 1
        elif event.key == pygame.K_DOWN:
            self.ship.moving["y"] -= 1
        elif event.key == pygame.K_F11:
            self.set_fullscreen()
        elif event.key == pygame.K_ESCAPE and self.fullscreen:
            self.set_fullscreen()
        
    def _check_keydown_event(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving["x"] += 1
        elif event.key == pygame.K_LEFT:
            self.ship.moving["x"] -= 1
        elif event.key == pygame.K_UP:
            self.ship.moving["y"] -= 1
        elif event.key == pygame.K_DOWN:
            self.ship.moving["y"] += 1

    def set_fullscreen(self):
        pygame.display.toggle_fullscreen()
        self.fullscreen = not self.fullscreen

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()

        pygame.display.flip()