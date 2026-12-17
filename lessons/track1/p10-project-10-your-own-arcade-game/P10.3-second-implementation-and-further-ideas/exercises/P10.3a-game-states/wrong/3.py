import random
import pygame

WIDTH, HEIGHT = 480, 640
PLAYER_SPEED = 6
ROCK_SIZE = 30
ROCK_SPEED = 5
SPAWN_EVERY = 30


def next_state(state, key):
    """Which screen to show after a key press on the current screen."""
    if state == "start" and key == pygame.K_SPACE:
        return "playing"
    if state == "game_over" and key == pygame.K_r:
        return "playing"
    return "start"


def new_game():
    """Everything that must be reset when a game starts."""
    player = pygame.Rect(0, 0, 50, 50)
    player.midbottom = (WIDTH // 2, HEIGHT - 20)
    return {"player": player, "rocks": [], "frame": 0, "score": 0}


def move_player(player, keys):
    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED
    player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


def update(game):
    """Advance one frame of play. Return True if the player was hit."""
    game["frame"] += 1
    if game["frame"] % SPAWN_EVERY == 0:
        x = random.randint(0, WIDTH - ROCK_SIZE)
        game["rocks"].append(pygame.Rect(x, -ROCK_SIZE, ROCK_SIZE, ROCK_SIZE))
    move_player(game["player"], pygame.key.get_pressed())
    for rock in game["rocks"]:
        rock.y += ROCK_SPEED
    remaining = [rock for rock in game["rocks"] if rock.top < HEIGHT]
    game["score"] += len(game["rocks"]) - len(remaining)
    game["rocks"] = remaining
    return game["player"].collidelist(remaining) != -1


def draw_text(screen, font, text, center):
    image = font.render(text, True, "white")
    screen.blit(image, image.get_rect(center=center))


def draw(screen, font, state, game):
    screen.fill((20, 24, 40))
    if state == "start":
        draw_text(screen, font, "DODGE", (WIDTH // 2, HEIGHT // 3))
        draw_text(screen, font, "Arrow keys to move. Space to start.", (WIDTH // 2, HEIGHT // 2))
        return
    pygame.draw.rect(screen, "orange", game["player"])
    for rock in game["rocks"]:
        pygame.draw.rect(screen, "lightgray", rock)
    draw_text(screen, font, f"Score: {game['score']}", (WIDTH // 2, 24))
    if state == "game_over":
        draw_text(screen, font, "Game over! Press R to play again.", (WIDTH // 2, HEIGHT // 2))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 32)
    state = "start"
    game = new_game()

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
                    game = new_game()              # a fresh game every time play starts
                if new != state:
                    print("state:", state, "->", new)
                state = new

        if state == "playing" and update(game):
            print("state: playing -> game_over")
            state = "game_over"

        draw(screen, font, state, game)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
