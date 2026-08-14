from random import randint
import pygame

class Bird:
    def __init__(self, images): self.images = images; self.reset()
    def reset(self): self.x, self.y, self.velocity, self.rotation, self.rotation_velocity, self.frame = 125, 260, 0, 0, 0, 0
    def flap(self): self.velocity = -12
    def update(self):
        self.frame = (self.frame + 1) % 6; self.y += self.velocity; self.velocity += 2
        if self.velocity < 0: self.rotation, self.rotation_velocity = 30, 0
        else: self.rotation_velocity += 1; self.rotation = max(-90, self.rotation - self.rotation_velocity)
    def draw(self, screen):
        image = self.images[self.frame // 2]; rotated = pygame.transform.rotozoom(image, self.rotation, 1); screen.blit(rotated, rotated.get_rect(center=(self.x + 16, self.y + 14)))
    @property
    def center(self): return self.x + 16, self.y + 14

class PipePair:
    WIDTH, GAP, SPEED = 50, 130, 5
    def __init__(self, images, x): self.images = images; self.reset(x)
    def reset(self, x=550): self.x, self.height, self.passed = x, randint(8, 23) * 10, False
    def update(self):
        self.x -= self.SPEED
        if self.x < -self.WIDTH: self.reset()
    def draw(self, screen):
        upper = pygame.transform.scale(self.images[0], (self.WIDTH, self.height)); lower = pygame.transform.scale(self.images[1], (self.WIDTH, 470 - self.height - self.GAP)); screen.blit(upper, (self.x, 0)); screen.blit(self.images[2], (self.x - 1.5, self.height - 22)); screen.blit(lower, (self.x, self.height + self.GAP)); screen.blit(self.images[3], (self.x - 1.5, self.height + self.GAP))
    def collides(self, center, radius=16):
        rects = (pygame.Rect(self.x - .5, 0, self.WIDTH, self.height), pygame.Rect(self.x - .5, self.height + self.GAP, self.WIDTH, 470 - self.height - self.GAP))
        return any((center[0] - max(r.left, min(center[0], r.right))) ** 2 + (center[1] - max(r.top, min(center[1], r.bottom))) ** 2 <= radius ** 2 for r in rects)
