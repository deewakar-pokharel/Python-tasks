import pygame
import sys
import time

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survive as Long as You Can")

# Colors
WHITE = (255, 255, 255)
PLAYER_COLOR = (0, 120, 255)
ENEMY_COLOR = (255, 50, 50)
TEXT_COLOR = (0, 0, 0)

clock = pygame.time.Clock()


player_size = 40
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 5


enemy_size = 40
enemy_x = 100
enemy_y = 100
enemy_speed = 2


font = pygame.font.SysFont(None, 36)

running = True
game_finished = False
start_time = time.time()
best_time = 0

while running:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_finished:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        if keys[pygame.K_UP]:
            player_y -= player_speed
        if keys[pygame.K_DOWN]:
            player_y += player_speed

        # Keep player inside the screen
        player_x = max(0, min(WIDTH - player_size, player_x))
        player_y = max(0, min(HEIGHT - player_size, player_y))

        # Enemy chases player
        if enemy_x < player_x:
            enemy_x += enemy_speed
        elif enemy_x > player_x:
            enemy_x -= enemy_speed

        if enemy_y < player_y:
            enemy_y += enemy_speed
        elif enemy_y > player_y:
            enemy_y -= enemy_speed

        # Create rectangles for collision detection
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        enemy_rect = pygame.Rect(enemy_x, enemy_y, enemy_size, enemy_size)

        if player_rect.colliderect(enemy_rect):
            game_finished = True
            survival_seconds = int(time.time() - start_time)
            if survival_seconds > best_time:
                best_time = survival_seconds

        # Draw everything
        pygame.draw.rect(screen, PLAYER_COLOR, player_rect)
        pygame.draw.rect(screen, ENEMY_COLOR, enemy_rect)

        # Display current survival time
        elapsed = int(time.time() - start_time)
        mins, secs = divmod(elapsed, 60)
        time_display = font.render(
            f"Survival Time: {mins:02}:{secs:02}", True, TEXT_COLOR)
        screen.blit(time_display, (10, 10))

        best_mins, best_secs = divmod(best_time, 60)
        best_time_display = font.render(
            f"Best Time: {best_mins:02}:{best_secs:02}", True, TEXT_COLOR)
        screen.blit(best_time_display, (10, 50))

    else:

        game_over_text = font.render("YOU GOT CAUGHT!", True, ENEMY_COLOR)
        survived_text = font.render(
            f"You survived for {mins:02}:{secs:02}", True, TEXT_COLOR)
        screen.blit(game_over_text, (WIDTH // 2 - 100, HEIGHT // 2 - 40))
        screen.blit(survived_text, (WIDTH // 2 - 120, HEIGHT // 2))

    pygame.display.update()

pygame.quit()
sys.exit()
