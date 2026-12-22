"""こうかとんクリッカー"""
from pathlib import Path

import pygame

# 画面と画像の設定
WIDTH, HEIGHT = 1280, 720
BIRD_CENTER = (WIDTH // 6, HEIGHT // 2)
BIRD_SIZE = (200, 200)
FIG_DIR = Path(__file__).resolve().parent / "fig"
FONT_NAMES = "meiryo,yugothic,msgothic,hiraginosans,hiraginokakugothicpro,notosanscjkjp"
TEXT_COLOR = (40, 30, 20)

# ゲームの設定
CLICK_POINT = 1  # 1回のクリックで増えるポイント
BUILDINGS = [  # 建物データベース（count が所持数）
    {"name": "カーソル", "price": 15, "cps": 1, "count": 0},
    {"name": "おばあちゃん", "price": 100, "cps": 10, "count": 0},
    {"name": "農場", "price": 1100, "cps": 80, "count": 0},
    {"name": "鉱山", "price": 12000, "cps": 470, "count": 0},
]


def load_bird():
    """こうかとん画像を指定サイズに収まるように読み込む"""
    image = pygame.image.load(FIG_DIR / "3.png").convert_alpha()
    rect = image.get_rect().fit(pygame.Rect((0, 0), BIRD_SIZE))
    return pygame.transform.smoothscale(image, rect.size)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("こうかとんクリッカー")
    font = pygame.font.SysFont(FONT_NAMES, 20)
    clock = pygame.time.Clock()

    bird = load_bird()
    bird_rect = bird.get_rect(center=BIRD_CENTER)
    bg = pygame.image.load(FIG_DIR / "pg_bg.jpg").convert()
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))
    buttons = [pygame.Rect(850, 100 + i * 70, 400, 60) for i in range(len(BUILDINGS))]
    score = 0
    running = True

    while running:
        # 自動でポイントを増やす
        dt = clock.tick(60) / 1000
        cps = sum(b["cps"] * b["count"] for b in BUILDINGS)
        score += cps * dt

        # 入力の処理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if bird_rect.collidepoint(event.pos):
                    score += CLICK_POINT
                for building, button in zip(BUILDINGS, buttons):
                    if button.collidepoint(event.pos) and score >= building["price"]:
                        score -= building["price"]
                        building["count"] += 1
                        building["price"] = int(building["price"] * 1.15)  # 値上がり

        # こうかとんとポイントの描画
        screen.blit(bg, (0, 0))
        screen.blit(bird, bird_rect)
        for message, y in ((f"こうかとんポイント：{int(score)}", 100), (f"毎秒：{cps:.1f}", 135)):
            text = font.render(message, True, TEXT_COLOR)
            screen.blit(text, text.get_rect(center=(WIDTH // 6, y)))

        # ショップの描画
        for building, button in zip(BUILDINGS, buttons):
            pygame.draw.rect(screen, (220, 210, 190), button)
            label = f'{building["name"]}  {building["price"]}pt  所持：{building["count"]}'
            benefit = f'1個で毎秒+{building["cps"]}'
            screen.blit(font.render(label, True, TEXT_COLOR), (button.x + 10, button.y + 4))
            screen.blit(font.render(benefit, True, (0, 90, 0)), (button.x + 10, button.y + 31))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()