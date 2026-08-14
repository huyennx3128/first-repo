import pygame
from game_config import AUDIO_DIR, BACKGROUND_DIR, BIRD_DIR, MESSAGE_DIR, NUMBER_DIR, PIPE_DIR

class Assets:
    def __init__(self):
        self.sounds = {n: pygame.mixer.Sound(AUDIO_DIR / f"{n}.wav") for n in ("wing", "swoosh", "point", "hit", "die")}
        self.background_day = self._scaled(BACKGROUND_DIR, "background-day.png", (400, 600)); self.background_night = self._scaled(BACKGROUND_DIR, "background-night.png", (400, 600)); self.base = self._scaled(BACKGROUND_DIR, "base.png", (400, 130))
        self.message = self._scaled(MESSAGE_DIR, "message.png", (200, 295)); self.prompt = self._scaled(MESSAGE_DIR, "prompt.png", (290, 50)); self.game_over = self._image(MESSAGE_DIR, "gameover.png"); self.panel_score = self._scaled(BACKGROUND_DIR, "panel_score.png", (260, 130))
        self.medals = {n: self._scaled(BACKGROUND_DIR, f"medal_{n}.png", (50, 50)) for n in ("gold", "bronze")}
        self.birds = [self._scaled(BIRD_DIR, f"yellowbird-{n}.png", (35, 28)) for n in ("downflap", "midflap", "upflap")]
        self.pipe_up = self._image(PIPE_DIR, "pipe-green2.png"); self.pipe_down = self._image(PIPE_DIR, "pipe-green1.png"); self.pipe_head_up = self._scaled(PIPE_DIR, "head-pipe1.png", (53, 22)); self.pipe_head_down = self._scaled(PIPE_DIR, "head-pipe2.png", (53, 22))
        self.numbers = [self._scaled(NUMBER_DIR, f"{i}.png", (16 if i == 1 else 24, 36)) for i in range(10)]; self.small_numbers = [self._scaled(NUMBER_DIR, f"number_small_{i}.png", (8 if i == 1 else 12, 18)) for i in range(10)]; self.icon = self._image(BIRD_DIR, "flappy_bird_icon.png")
    @staticmethod
    def _image(directory, filename): return pygame.image.load(directory / filename).convert_alpha()
    @classmethod
    def _scaled(cls, directory, filename, size): return pygame.transform.scale(cls._image(directory, filename), size)
