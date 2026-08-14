import pygame
from assets_loader import Assets
from entities import Bird, PipePair
from game_config import ASSETS_DIR, GROUND_Y

class FlappyBirdGame:
    def __init__(self):
        pygame.init(); pygame.mixer.init(); self.screen = pygame.display.set_mode((400, 600)); pygame.display.set_caption("FLAPPY BIRD")
        self.assets = Assets(); pygame.display.set_icon(self.assets.icon); self.clock = pygame.time.Clock(); self.bird = Bird(self.assets.birds); self.pipe_images = (self.assets.pipe_up, self.assets.pipe_down, self.assets.pipe_head_up, self.assets.pipe_head_down); self.pipes = []; self.high_score = self.load_score(); self.reset(); self.active = False; self.day = True; self.running = True
    def load_score(self):
        try: return int((ASSETS_DIR / "highscore.txt").read_text())
        except (OSError, ValueError): return 0
    def save_score(self): (ASSETS_DIR / "highscore.txt").write_text(str(self.high_score))
    def reset(self): self.bird.reset(); self.pipes = [PipePair(self.pipe_images, x) for x in (400, 600, 800)]; self.base_x = [0, 400, 800]; self.score = 0; self.paused = False; self.crashed = False
    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT: self.running = False
            elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 3: self.day = not self.day
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                if not self.active: self.active = True; self.bird.flap(); self.assets.sounds["swoosh"].play()
                elif self.crashed and not self.paused: continue
                elif self.paused: self.reset(); self.active = False; self.assets.sounds["swoosh"].play()
                else: self.bird.flap(); self.assets.sounds["wing"].play()
    def score_draw(self, images, value, x, y):
        for digit in str(value): image = images[int(digit)]; self.screen.blit(image, (x, y)); x += image.get_width() - 3
    def update(self):
        if not self.active or self.paused: return
        self.bird.update()
        if not self.crashed:
            for pipe in self.pipes:
                old_x = pipe.x; pipe.update()
                if not pipe.passed and old_x >= 75 > pipe.x: self.score += 1; pipe.passed = True; self.assets.sounds["point"].play()
                if pipe.collides(self.bird.center):
                    self.crashed = True
                    self.assets.sounds["hit"].play()
                    break
            self.base_x = [x - 5 if x > -395 else 800 for x in self.base_x]
        if self.bird.center[1] + 16 >= GROUND_Y:
            self.paused = True
            self.assets.sounds["die"].play()
        self.high_score = max(self.high_score, self.score); self.save_score()
    def draw(self):
        a = self.assets; self.screen.blit(a.background_day if self.day else a.background_night, (0, 0))
        if not self.active: self.screen.blit(a.base, (0, GROUND_Y)); self.screen.blit(a.message, (100, 75)); self.screen.blit(a.prompt, (55, 500)); self.bird.draw(self.screen); return
        for x in self.base_x: self.screen.blit(a.base, (x, GROUND_Y))
        for pipe in self.pipes: pipe.draw(self.screen)
        self.bird.draw(self.screen); self.score_draw(a.numbers, self.score, 200 - len(str(self.score)) * 10, 30)
        if self.paused: self.screen.blit(a.game_over, (104, 150)); self.screen.blit(a.panel_score, (70, 230)); self.score_draw(a.small_numbers, self.high_score, 270, 320); self.score_draw(a.small_numbers, self.score, 270, 270); self.screen.blit(a.medals["gold" if self.score == self.high_score else "bronze"], (101, 278))
    def run(self):
        while self.running: self.clock.tick(30); self.handle_events(); self.update(); self.draw(); pygame.display.flip()
        pygame.quit()
