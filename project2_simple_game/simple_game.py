"""
Project 2: Simple Game
-----------------------
Move the blue player square with the arrow keys or W/A/S/D.
Avoid the red enemy -- if it touches you, it's Game Over!
Reach the yellow treasure to win!

Things for YOU to try:
 - Fill in the move_enemy() function so the enemy actually moves.
 - Change the draw_player_up/down/left/right functions to make
   the player look cooler. Right now they're just squares with a
   little black triangle showing which way they're facing.
 - Move TREASURE_X / TREASURE_Y or ENEMY_START_X / ENEMY_START_Y
   to change where things start.
"""

import pygame

pygame.init()

# ----- Window settings -----
WIDTH = 800
HEIGHT = 600
BORDER_THICKNESS = 10
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Game")

# ----- Colors -----
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

BACKGROUND = BLACK
FOREGROUND = WHITE

# ----- Sizes and speed -----
SQUARE_SIZE = 40
PLAYER_SPEED = 5

# ----- Starting positions -----
ENEMY_START_X = 100
ENEMY_START_Y = 100
TREASURE_X = WIDTH - 100
TREASURE_Y = HEIGHT - 100

# ----- directions -----
UP = 1
DOWN = 2
LEFT = 3
RIGHT = 4

# A custom event that fires once every second. We use it to move the
# enemy on a timer, instead of moving it every single frame.
ENEMY_MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ENEMY_MOVE_EVENT, 10)  # 1000 milliseconds = 1 second


# =========================================================
#  EDIT ME! Four functions that draw the player.
#  Each one draws a blue square plus a little black triangle
#  that points the direction the player is facing.
#  Try changing the color, size, or shape of the triangle --
#  or draw something completely different!
# =========================================================
def draw_player_up(surface, x, y):
    pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
    print(UP)
    pygame.draw.polygon(surface, WHITE, [
        [x + SQUARE_SIZE // 2, y],
        [x + 10, y + 12],
        [x + SQUARE_SIZE - 10, y + 12],
    ])


def draw_player_down(surface, x, y):
    pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
    print(DOWN)
    pygame.draw.polygon(surface, WHITE, [
        [x + SQUARE_SIZE // 2, y + SQUARE_SIZE],
        [x + 10, y + SQUARE_SIZE - 12],
        [x + SQUARE_SIZE - 10, y + SQUARE_SIZE - 12],
    ])


def draw_player_left(surface, x, y):
    pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
    print(LEFT)
    pygame.draw.polygon(surface, WHITE, [
        [x, y + SQUARE_SIZE // 2],
        [x + 12, y + 10],
        [x + 12, y + SQUARE_SIZE - 10],
    ])


def draw_player_right(surface, x, y):
    pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
    print(RIGHT)
    pygame.draw.polygon(surface, WHITE, [
        [x + SQUARE_SIZE, y + SQUARE_SIZE // 2],
        [x + SQUARE_SIZE - 12, y + 10],
        [x + SQUARE_SIZE - 12, y + SQUARE_SIZE - 10],
    ])


def draw_player(surface, x, y, direction):
    if direction == UP:
        draw_player_up(surface, x, y)
    elif direction == DOWN:
        draw_player_down(surface, x, y)
    elif direction == LEFT:
        draw_player_left(surface, x, y)
    elif direction == RIGHT:
        draw_player_right(surface, x, y)


def draw_enemy(surface, x, y):
    pygame.draw.rect(surface, RED, [x, y, SQUARE_SIZE, SQUARE_SIZE])


def draw_treasure(surface, x, y):
    pygame.draw.rect(surface, YELLOW, [x, y, SQUARE_SIZE, SQUARE_SIZE])


def draw_border(surface):
    pygame.draw.rect(surface, GREEN, [0, 0, WIDTH, HEIGHT], BORDER_THICKNESS)


# =========================================================
#  EDIT ME! Make the enemy do something once every second.
#  This function is called automatically every second by the
#  game loop below. Right now it does nothing at all.
#
#  Ideas to try:
#   - move the enemy one step toward the player (player_x, player_y)
#   - move the enemy in a random direction
#   - move the enemy back and forth between two points
#
#  This function takes the current positions as arguments and returns
#  the enemy's new (x, y) position.
# =========================================================
def move_enemy(enemy_x, enemy_y, player_x, player_y):
    return enemy_x, enemy_y

# ===================================================================
#  EDIT ME! Make the player do something when a key has been pressed.
#  This function is called automatically whenever a key is pressed.
#  Right now it does nothing at all.
#  It should update player_x, player_y, and player_direction
#  and return them.
#
# =========================================================

def move_player(player_x, player_y, player_direction, keys):
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        pass
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        pass
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        pass
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        pass
    return player_x, player_y, player_direction

# ===================================================================
#
# These are for controlling the game logic.
# We don't need to touch them.
#
# ===================================================================

def show_message(surface, text):
    font = pygame.font.SysFont(None, 80)
    label = font.render(text, True, FOREGROUND)
    rect = label.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    surface.blit(label, rect)


def show_instructions(surface):
    font = pygame.font.SysFont(None, 24)
    label = font.render("Arrows or WASD to move", True, FOREGROUND)
    surface.blit(label, (20, HEIGHT - 30))


def main():
    clock = pygame.time.Clock()
    running = True

    # ----- Player state -----
    player_x = WIDTH // 2
    player_y = HEIGHT // 2
    player_direction = DOWN   # UP, DOWN, LEFT, or RIGHT

    # ----- Enemy state -----
    enemy_x = ENEMY_START_X
    enemy_y = ENEMY_START_Y

    # ----- Game state: "playing", "game_over", or "you_win" -----
    game_state = "playing"

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == ENEMY_MOVE_EVENT and game_state == "playing":
                enemy_x, enemy_y = move_enemy(enemy_x, enemy_y, player_x, player_y)

        if game_state == "playing":
            keys = pygame.key.get_pressed()

            # Get the new player position and direction after moving.
            player_x, player_y, player_direction = move_player(player_x, player_y, 
                                                               player_direction, keys)

            # Keep the player inside the green border.
            player_x = max(BORDER_THICKNESS, min(player_x, WIDTH - BORDER_THICKNESS - SQUARE_SIZE))
            player_y = max(BORDER_THICKNESS, min(player_y, HEIGHT - BORDER_THICKNESS - SQUARE_SIZE))

            player_rect = pygame.Rect(player_x, player_y, SQUARE_SIZE, SQUARE_SIZE)
            enemy_rect = pygame.Rect(enemy_x, enemy_y, SQUARE_SIZE, SQUARE_SIZE)
            treasure_rect = pygame.Rect(TREASURE_X, TREASURE_Y, SQUARE_SIZE, SQUARE_SIZE)

            if player_rect.colliderect(enemy_rect):
                game_state = "game_over"
            elif player_rect.colliderect(treasure_rect):
                game_state = "you_win"

        screen.fill(BACKGROUND)
        draw_treasure(screen, TREASURE_X, TREASURE_Y)
        draw_enemy(screen, enemy_x, enemy_y)
        draw_player(screen, player_x, player_y, player_direction)
        draw_border(screen)
        show_instructions(screen)

        if game_state == "game_over":
            show_message(screen, "Game Over")
        elif game_state == "you_win":
            show_message(screen, "You Win!")

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


main()
