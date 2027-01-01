import sys

import pygame

from settings.settings import Settings
from player_ship.ship import Ship
from bullets.bullet import Bullet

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
        self.bullets = pygame.sprite.Group()

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self.ship.update()
            self._update_bullet()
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

    def _check_keydown_event(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving["x"] += 1
        elif event.key == pygame.K_LEFT:
            self.ship.moving["x"] -= 1
        elif event.key == pygame.K_UP:
            self.ship.moving["y"] -= 1
        elif event.key == pygame.K_DOWN:
            self.ship.moving["y"] += 1
        elif event.key == pygame.K_F11:
            self._set_fullscreen()
        elif event.key == pygame.K_ESCAPE and self.fullscreen:
            self._set_fullscreen()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_event(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving["x"] -= 1
        elif event.key == pygame.K_LEFT:
            self.ship.moving["x"] += 1
        elif event.key == pygame.K_UP:
            self.ship.moving["y"] += 1
        elif event.key == pygame.K_DOWN:
            self.ship.moving["y"] -= 1

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _set_fullscreen(self):
        pygame.display.toggle_fullscreen()
        self.fullscreen = not self.fullscreen

    def _update_bullet(self):
        """Update position of bullets and get rid of old bullets."""
        # Update bullet positions.
        self.bullets.update()

        # Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        
    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()

        pygame.display.flip()