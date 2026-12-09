"""Entry point of the Egyptian Domino game.  Run:  python main.py"""
import sys

import pygame

from game.game_manager import Game_Manager
from gui.menu import Main_Menu
from gui.game_screen import Game_Screen
from gui.theme import WIDTH, HEIGHT

FPS = 60


def initialize_pygame():
    """Initialise pygame and create the (scalable) window. Returns (screen, clock)."""
    pygame.init()
    pygame.display.set_caption("Domino - Egyptian Edition | ALPANA ELAFDAL")
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.RESIZABLE)
    except pygame.error:                       # very old drivers
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
    return screen, pygame.time.Clock()


def create_game(mode, difficulty=None, screen=None):
    """Create a new game (Game_Manager + Game_Screen) for the selected mode."""
    manager = Game_Manager(game_mode=mode, difficulty=difficulty or "medium")
    return Game_Screen(screen, manager)


def handle_events(app):
    """Process application events. Returns False when the program should quit."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if app["view"] == "menu":
            app["menu"].handle_events(event)
        else:
            app["game"].handle_events(event)
    return True


def run_game():
    """Main application loop: menu <-> game."""
    screen, clock = initialize_pygame()
    app = {"view": "menu", "menu": Main_Menu(screen), "game": None}
    running = True
    while running:
        running = handle_events(app)

        if app["view"] == "menu":
            choice = app["menu"].get_selected_mode()
            if choice:
                if choice["mode"] == "exit":
                    break
                app["game"] = create_game(choice["mode"], choice["difficulty"], screen)
                app["view"] = "game"
                app["menu"].reset()
            else:
                app["menu"].draw()
        else:
            game = app["game"]
            game.update()
            game.draw()
            if game.exit_to_menu:
                app["view"], app["game"] = "menu", None
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    run_game()
