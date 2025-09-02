import os
os.environ["SDL_AUDIODRIVER"] = "dummy"  # silence ALSA errors on WSL

import pygame, sys, random

# Initialize pygame
pygame.init()
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24, bold=True)

# Colors
WHITE, BLACK, GROUND = (255, 255, 255), (0, 0, 0), (180, 180, 180)

# Game constants
DINO_W, DINO_H = 44, 60
CACTUS_W, CACTUS_H = 20, 40
GRAVITY = 0.6
JUMP_STRENGTH = -12
SPEED = 6


class Dino:
    def __init__(self):
        self.rect = pygame.Rect(80, HEIGHT - DINO_H - 30, DINO_W, DINO_H)
        self.vel_y = 0
        self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False

    def update(self):
        self.vel_y += GRAVITY
        self.rect.y += self.vel_y
        if self.rect.bottom >= HEIGHT - 30:
            self.rect.bottom = HEIGHT - 30
            self.on_ground = True

    def draw(self, surf):
        pygame.draw.rect(surf, (50, 200, 50), self.rect, border_radius=6)


class Cactus:
    def __init__(self):
        self.rect = pygame.Rect(
            WIDTH, HEIGHT - CACTUS_H - 30, CACTUS_W, CACTUS_H
        )

    def update(self):
        self.rect.x -= SPEED

    def draw(self, surf):
        pygame.draw.rect(surf, (0, 150, 0), self.rect, border_radius=4)


def game():
    dino = Dino()
    cacti = []
    score = 0
    game_over = False
    spawn_timer = 0

    while True:
        dt = clock.tick(60) / 1000.0
        screen.fill(WHITE)

        # Events
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key in (pygame.K_SPACE, pygame.K_UP):
                    if not game_over:
                        dino.jump()
                    else:
                        return  # restart
                if e.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()

        if not game_over:
            # Spawn cacti
            spawn_timer += dt
            if spawn_timer > random.uniform(1.0, 2.0):
                spawn_timer = 0
                cacti.append(Cactus())

            # Update
            dino.update()
            for c in cacti:
                c.update()
            cacti = [c for c in cacti if c.rect.right > 0]

            # Collision
            for c in cacti:
                if dino.rect.colliderect(c.rect):
                    game_over = True

            # Score
            score += 1

        # Ground
        pygame.draw.line(
            screen, GROUND, (0, HEIGHT - 30), (WIDTH, HEIGHT - 30), 2
        )

        # Draw
        dino.draw(screen)
        for c in cacti:
            c.draw(screen)

        # HUD
        scr_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(scr_text, (10, 10))

        if game_over:
            go_text = font.render(
                "GAME OVER - Press SPACE to restart", True, BLACK
            )
            screen.blit(
                go_text, ((WIDTH - go_text.get_width()) // 2, HEIGHT // 2)
            )

        pygame.display.flip()


# Run loop (restart support)
if __name__ == "__main__":
    while True:
        game()