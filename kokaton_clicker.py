"""こうかとんクリッカー"""
from pathlib import Path

import pygame

WIDTH, HEIGHT = 1280, 720
BIRD_CENTER = (WIDTH // 6, HEIGHT // 2)
BIRD_SIZE = (200, 200)
BIRD_IMAGE = Path(__file__).resolve().parent / "fig" / "3.png"
BG_IMAGE = Path(__file__).resolve().parent / "fig" / "pg_bg.jpg"
FONT_NAMES = "meiryo,yugothic,msgothic,hiraginosans,hiraginokakugothicpro,notosanscjkjp"


def load_bird():
    image = pygame.image.load(BIRD_IMAGE).convert_alpha()
    rect = image.get_rect().fit(pygame.Rect((0, 0), BIRD_SIZE))
    return pygame.transform.smoothscale(image, rect.size)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("こうかとんクリッカー")
    font = pygame.font.SysFont(FONT_NAMES, 20)
    clock = pygame.time.Clock()
    bird = load_bird()
    bg = pygame.image.load(BG_IMAGE).convert()
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))
    bird_rect = bird.get_rect(center=BIRD_CENTER)
    score = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if bird_rect.collidepoint(event.pos):
                    score += 1

        screen.blit(bg, (0, 0))
        screen.blit(bird, bird_rect)
        text = font.render(f"こうかとんポイント：{score}", True, (40, 30, 20))
        screen.blit(text, text.get_rect(center=(WIDTH // 6, 100)))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
