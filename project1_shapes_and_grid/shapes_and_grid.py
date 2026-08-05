"""
Project 1: Shapes and Coordinates
----------------------------------
This program opens a window and draws some example shapes.

Press G to turn a coordinate grid on and off. The grid can help you
figure out where to put your shapes -- every shape is positioned using
(x, y) coordinates, where (0, 0) is the TOP LEFT corner of the window,
x gets bigger going RIGHT, and y gets bigger going DOWN.

YOUR JOB: scroll down to the draw_shapes() function and try changing
the numbers, changing the colors, and adding your own shapes!
"""

import pygame

pygame.init()
pygame.font.init()

# ----- Window settings -----
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Drawing")

# ----- Colors (Red, Green, Blue) -----
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (160, 32, 240)
ORANGE = (255, 140, 0)
GRAY = (200, 200, 200)

# Background color.
BACKGROUND = WHITE

# Space between grid lines, in pixels
GRID_SIZE = 50


# =========================================================
#  EDIT ME! This is the only function you need to change.
#  Every shape in the window is drawn right here. Try
#  changing colors and numbers, or add your own shapes
#  below the ones that are already here.
# =========================================================
def draw_shapes(surface):
    # A rectangle:
    #   pygame.draw.rect(surface, color, [x, y, width, height])
    pygame.draw.rect(surface, RED, [50, 50, 100, 60])

    # A circle:
    #   pygame.draw.circle(surface, color, [x, y], radius)
    pygame.draw.circle(surface, BLUE, [300, 100], 40)

    # A straight line:
    #   pygame.draw.line(surface, color, [x1, y1], [x2, y2], thickness)
    pygame.draw.line(surface, BLACK, [400, 50], [500, 150], 5)

    # An oval / ellipse (a rectangle with rounded-off shape):
    #   pygame.draw.ellipse(surface, color, [x, y, width, height])
    pygame.draw.ellipse(surface, GREEN, [550, 50, 120, 60])

    # A triangle -- a polygon made from 3 points:
    #   pygame.draw.polygon(surface, color, [[x1,y1], [x2,y2], [x3,y3]])
    pygame.draw.polygon(surface, PURPLE, [[100, 250], [150, 350], [50, 350]])

    # A square OUTLINE. The last number is the line thickness.
    # Change it to 0 to make it a solid filled square instead!
    pygame.draw.rect(surface, ORANGE, [250, 250, 100, 100], 5)

    # A five-point-ish shape made from more points -- polygons can
    # have as many points as you want:
    pygame.draw.polygon(surface, YELLOW, [
        [450, 250], [480, 300], [530, 300], [490, 335], [505, 385],
        [450, 355], [395, 385], [410, 335], [370, 300], [420, 300],
    ])

    # ----- Try adding your own shape below this line! -----


# =========================================================
#  Grid drawing -- you probably don't need to change this,
#  but you can if you want the grid to look different.
# =========================================================
def draw_grid(surface):
    font = pygame.font.SysFont(None, 16)
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(surface, GRAY, [x, 0], [x, HEIGHT])
        label = font.render(str(x), True, GRAY)
        surface.blit(label, (x + 2, 2))
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(surface, GRAY, [0, y], [WIDTH, y])
        label = font.render(str(y), True, GRAY)
        surface.blit(label, (2, y + 2))


def draw_instructions(surface):
    font = pygame.font.SysFont(None, 24)
    label = font.render("Press G to toggle the grid", True, BLACK)
    surface.blit(label, (20, HEIGHT - 30))

########################################################################
# main function to set up an run everything.
# DON'T TOUCH THIS.
# If you really want to change this, move to project 2 or 3.
########################################################################
def main():
    clock = pygame.time.Clock()
    show_grid = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    show_grid = not show_grid

        screen.fill(BACKGROUND)

        if show_grid:
            draw_grid(screen)

        draw_shapes(screen)
        draw_instructions(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


main()
