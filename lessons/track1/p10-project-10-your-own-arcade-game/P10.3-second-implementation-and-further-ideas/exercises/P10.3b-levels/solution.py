import random
from pathlib import Path
import pygame

WIDTH, HEIGHT = 480, 640
PLAYER_SPEED = 6
ROCK_SIZE = 30
HIGH_SCORE_FILE = Path("highscore.txt")


def level(score):
    return 1 + score // 10                 # a new level every 10 points


def rock_speed(score):
    return 4 + level(score)                # rocks fall faster each level


def spawn_interval(score):
    return max(10, 32 - 3 * level(score))  # and arrive more often, down to a limit


def load_high_score(path=HIGH_SCORE_FILE):
    try:
        return int(path.read_text())
    except (FileNotFoundError, ValueError):   # no file yet, or nonsense inside it
        return 0


def save_high_score(score, path=HIGH_SCORE_FILE):
    path.write_text(str(score))


def next_state(state, key):
    if state == "start" and key == pygame.K_SPACE:
        return "playing"
    if state == "game_over" and key == pygame.K_r:
        return "playing"
    return state


def new_game():
    player = pygame.Rect(0, 0, 50, 50)
    player.midbottom = (WIDTH // 2, HEIGHT - 20)
    return {"player": player, "rocks": [], "frame": 0, "score": 0}


def update(game, keys):
    game["frame"] += 1
    if game["frame"] % spawn_interval(game["score"]) == 0:
        x = random.randint(0, WIDTH - ROCK_SIZE)
        game["rocks"].append(pygame.Rect(x, -ROCK_SIZE, ROCK_SIZE, ROCK_SIZE))
    player = game["player"]
    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED
    player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))
    speed = rock_speed(game["score"])
    for rock in game["rocks"]:
        rock.y += speed
    remaining = [rock for rock in game["rocks"] if rock.top < HEIGHT]
    game["score"] += len(game["rocks"]) - len(remaining)
    game["rocks"] = remaining
    return player.collidelist(remaining) != -1


def draw_text(screen, font, text, center):
    image = font.render(text, True, "white")
    screen.blit(image, image.get_rect(center=center))


def draw(screen, font, state, game, best):
    screen.fill((20, 24, 40))
    if state == "start":
        draw_text(screen, font, "DODGE", (WIDTH // 2, HEIGHT // 3))
        draw_text(screen, font, "Arrow keys to move. Space to start.", (WIDTH // 2, HEIGHT // 2))
        draw_text(screen, font, f"High score: {best}", (WIDTH // 2, HEIGHT // 2 + 40))
        return
    pygame.draw.rect(screen, "orange", game["player"])
    for rock in game["rocks"]:
        pygame.draw.rect(screen, "lightgray", rock)
    score = game["score"]
    draw_text(screen, font, f"Score: {score}   Level: {level(score)}   Best: {best}", (WIDTH // 2, 24))
    if state == "game_over":
        draw_text(screen, font, "Game over! Press R to play again.", (WIDTH // 2, HEIGHT // 2))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)
    best = load_high_score()
    state, game = "start", new_game()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                new = next_state(state, event.key)
                if new == "playing" and state != "playing":
                    game = new_game()
                state = new

        if state == "playing" and update(game, pygame.key.get_pressed()):
            state = "game_over"
            if game["score"] > best:            # a new record: remember it
                best = game["score"]
                save_high_score(best)

        draw(screen, font, state, game, best)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
