import random
import pygame

WIDTH, HEIGHT = 480, 640
PLAYER_SPEED = 6
ROCK_SIZE = 30
ROCK_SPEED = 5
SPAWN_EVERY = 30


def move_player(player, keys):
    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED
    player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


def spawn_rock():
    x = random.randint(0, WIDTH - ROCK_SIZE)
    return pygame.Rect(x, -ROCK_SIZE, ROCK_SIZE, ROCK_SIZE)


def update_rocks(rocks):
    """Move the rocks down. Return (rocks still on screen, how many fell off)."""
    for rock in rocks:
        rock.y += ROCK_SPEED
    remaining = [rock for rock in rocks if rock.top < HEIGHT]
    return remaining, len(rocks) - len(remaining)


def draw_text(screen, font, text, center):
    image = font.render(text, True, "white")      # True = smooth edges
    screen.blit(image, image.get_rect(center=center))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)             # None = pygame's built-in font
    player = pygame.Rect(0, 0, 50, 50)
    player.midbottom = (WIDTH // 2, HEIGHT - 20)
    rocks = []
    frame = 0
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        frame += 1
        if frame % SPAWN_EVERY == 0:
            rocks.append(spawn_rock())
        move_player(player, pygame.key.get_pressed())
        rocks, dodged = update_rocks(rocks)
        score += dodged                            # one point per rock dodged
        hit = player.collidelist(rocks) != -1

        screen.fill((20, 24, 40))
        pygame.draw.rect(screen, "orange", player)
        for rock in rocks:
            pygame.draw.rect(screen, "lightgray", rock)
        draw_text(screen, font, f"Score: {score}", (WIDTH // 2, 24))
        if hit:
            draw_text(screen, font, "Game over!", (WIDTH // 2, HEIGHT // 2))
        pygame.display.flip()

        if hit:
            pygame.time.wait(2000)                 # leave the message up for 2 seconds
            running = False
        clock.tick(60)
    pygame.quit()
    print("Final score:", score)


if __name__ == "__main__":
    main()
