import random
import pygame

WIDTH, HEIGHT, SIZE = 480, 320, 30

def play(moves, seed=1):
    random.seed(seed)                           # the same rocks every run
    player = pygame.Rect(WIDTH // 2, HEIGHT - 40, 40, 40)
    rocks, score = [], 0
    for frame, move in enumerate(moves):
        if frame % 15 == 0:
            rocks.append(pygame.Rect(random.randrange(0, WIDTH - SIZE), -SIZE, SIZE, SIZE))
        player.x = max(0, min(player.x + move * 6, WIDTH - player.width))
        for rock in rocks:
            rock.move_ip(0, 5)
        score += sum(rock.top > HEIGHT for rock in rocks)
        rocks = [rock for rock in rocks if rock.top <= HEIGHT]
        if player.collidelist(rocks) != -1:
            return f"hit on frame {frame}, score {score}"
    return f"survived {len(moves)} frames, score {score}"

print(play([0] * 400))
print(play([-1] * 400))
print(play([1, 1, 1, -1, -1, -1] * 70))