"""Start screen, main menu, difficulty selection and rules screen."""
import pygame

from gui import theme
from gui.components import Button, draw_panel
from gui.theme import (WIDTH, HEIGHT, GOLD, IVORY, SAND, draw_text, draw_eye_of_horus, draw_frieze,
                       draw_pyramids_scene, LAPIS_DARK)

LEVELS = ["easy", "medium", "hard", "expert"]


class Main_Menu:
    """Screens: splash (Start) -> main menu -> difficulty (Player vs AI only) / rules."""

    def __init__(self, screen):
        self.screen = screen
        self.state = "splash"
        self.selected = None                       # {'mode': 'pve'|'pvp'|'exit', 'difficulty': str}
        self.background = pygame.Surface((WIDTH, HEIGHT))
        draw_pyramids_scene(self.background)
        self._build_buttons()

    # ------------------------------------------------------------- layout
    def _build_buttons(self):
        cx = WIDTH // 2
        self.buttons = {
            "splash": [Button(cx - 190, 470, 380, 76, "start", "start")],
            "main": [Button(cx - 190, 290, 380, 62, "pve", "pve"),
                     Button(cx - 190, 368, 380, 62, "pvp", "pvp"),
                     Button(cx - 190, 446, 380, 62, "rules", "rules"),
                     Button(cx - 190, 524, 380, 62, "exit", "exit")],
            "difficulty": [Button(cx - 210, 240 + i * 92, 420, 62, lvl, lvl) for i, lvl in enumerate(LEVELS)]
                          + [Button(cx - 110, 620, 220, 54, "back", "back")],
            "rules": [Button(cx - 110, 620, 220, 54, "back", "back")],
        }

    # --------------------------------------------------------------- draw
    def draw(self):
        self.screen.blit(self.background, (0, 0))
        draw_frieze(self.screen, pygame.Rect(0, 0, WIDTH, 52))
        draw_frieze(self.screen, pygame.Rect(0, HEIGHT - 52, WIDTH, 52))
        if self.state in ("splash", "main"):
            draw_eye_of_horus(self.screen, WIDTH // 2, 118, 150)
            draw_text(self.screen, theme.tr("title"), (WIDTH // 2, 210), 96, GOLD, bold=True, title=True)
            draw_text(self.screen, theme.tr("subtitle"), (WIDTH // 2, 262), 32, IVORY, title=True)
        elif self.state == "difficulty":
            draw_text(self.screen, theme.tr("choose_level"), (WIDTH // 2, 150), 52, GOLD, bold=True, title=True)
        elif self.state == "rules":
            draw_text(self.screen, theme.tr("rules"), (WIDTH // 2, 120), 52, GOLD, bold=True, title=True)

        if self.state == "rules":
            panel = pygame.Rect(WIDTH // 2 - 440, 170, 880, 420)
            draw_panel(self.screen, panel)
            for i, line in enumerate(theme.tr("rules_text")):
                draw_text(self.screen, line, (WIDTH // 2, 215 + i * 55), 26, IVORY)

        for button in self.buttons[self.state]:
            button.draw(self.screen)
        if self.state == "difficulty":
            for i, lvl in enumerate(LEVELS):
                draw_text(self.screen, theme.tr(lvl + "_d"), (WIDTH // 2, 240 + i * 92 + 80), 20, SAND)

    # ------------------------------------------------------------- events
    def handle_events(self, event):
        for button in self.buttons[self.state]:
            if not button.handle_event(event):
                continue
            key = button.key
            if key == "start":
                self.state = "main"
            elif key == "pve":
                self.state = "difficulty"
            elif key == "pvp":
                self.selected = {"mode": "pvp", "difficulty": None}
            elif key == "rules":
                self.state = "rules"
            elif key == "exit":
                self.selected = {"mode": "exit", "difficulty": None}
            elif key == "back":
                self.state = "main"
            elif key in LEVELS:
                self.selected = {"mode": "pve", "difficulty": key}
            break

    def get_selected_mode(self):
        """Return the chosen mode dict once the player decided, else None."""
        return self.selected

    def reset(self):
        self.selected = None
        self.state = "main"
