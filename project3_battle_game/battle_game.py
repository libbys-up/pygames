"""
Project 3: Battle Game
------------------------
This is like Project 2, but the player and enemy are now OBJECTS that
have hp (health), attack, and defense. When you run into the enemy on
the map, the screen changes to a turn-based battle,

Controls on the map:
    Arrows or WASD to move

Controls in battle:
    A = Attack
    M = Magic  (only works after you've picked up the treasure!)
    R = Run away
    SPACE / ENTER = continue after a message

Things for you to try:
 - Fill in Enemy.move() so the enemy moves around the map.
 - Fill in Player.do_attack_animation() / do_magic_animation() and
   Enemy.do_attack_animation() to draw something cooler than the
   simple line / circle that's there now.
 - Change the hp / attack / defense numbers in __init__ to make
   battles harder or easier.
"""

import random

import pygame

pygame.init()

# ----- Window settings -----
WIDTH = 800
HEIGHT = 600
BORDER_THICKNESS = 10
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Battle Game")

# ----- Colors -----
#               R    G    B
WHITE      = (255, 255, 255)
BLACK      = (  0,   0,   0)
GREEN      = (  0, 200,   0)
DARK_GREEN = (  0, 120,   0)
BLUE       = (  0,   0, 255)
RED        = (255,   0,   0)
YELLOW     = (255, 255,   0)
PURPLE     = (160,  32, 240)
DARK_BLUE  = ( 20,  20,  60)

BACKGROUND = BLACK
FOREGROUND = WHITE

# ----- Sizes and speed -----
SQUARE_SIZE = 40
PLAYER_SPEED = 5

# ----- Starting positions on the map -----
ENEMY_START_X = 100
ENEMY_START_Y = 100
TREASURE_X = WIDTH - 100
TREASURE_Y = HEIGHT - 100

# Positions used only during battle (not on the map)
PLAYER_BATTLE_POS = (150, 380)
ENEMY_BATTLE_POS = (550, 180)

# How many frames an attack/magic animation lasts. 60 frames = 1 second.
ANIMATION_FRAMES = 40

# directions that the player or enemy could face.
UP    = 1
DOWN  = 2
LEFT  = 3
RIGHT = 4

# used in Game.battle_phase:
# battle phases (different states that the battle screen could be in)
PLAYER_ATTACK_ANIM = 1 # The player's attack animation is happening
PLAYER_MAGIC_ANIM  = 2 # The player's magic animation is happening
ENEMY_ATTACK_ANIM  = 3 # The enemy's attack animation is happening
MENU               = 4 # We're in the memu waiting for input.
MESSAGE            = 5

# used in Game.state:
# game states
MAP       = 1 # traversing the map
BATTLE    = 2 # in a battle
YOU_WIN   = 3 # you won the battle (you win screen)
GAME_OVER = 4 # you lost the battle (game over screen)


##########################################################################
#  The Player -- an OBJECT that remembers its own position,
#  facing direction, hp, attack, magic, and defense.
##########################################################################
class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.direction = DOWN
        self.hp = 30
        self.max_hp = 30
        self.attack = 2
        self.magic = 7
        self.defense = 2
        self.has_treasure = False

    def get_rect(self):
        return pygame.Rect(self.x, self.y, SQUARE_SIZE, SQUARE_SIZE)

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    # ----- EDIT ME! Four methods that draw the player facing -----
    # each direction. Right now they're a blue square with a little
    # triangle showing which way is "forward".
    def draw_up(self, surface, x, y):
        pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
        pygame.draw.polygon(surface, FOREGROUND, [
            [x + SQUARE_SIZE // 2, y],
            [x + 10, y + 12],
            [x + SQUARE_SIZE - 10, y + 12],
        ])

    def draw_down(self, surface, x, y):
        pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
        pygame.draw.polygon(surface, FOREGROUND, [
            [x + SQUARE_SIZE // 2, y + SQUARE_SIZE],
            [x + 10, y + SQUARE_SIZE - 12],
            [x + SQUARE_SIZE - 10, y + SQUARE_SIZE - 12],
        ])

    def draw_left(self, surface, x, y):
        pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
        pygame.draw.polygon(surface, FOREGROUND, [
            [x, y + SQUARE_SIZE // 2],
            [x + 12, y + 10],
            [x + 12, y + SQUARE_SIZE - 10],
        ])

    def draw_right(self, surface, x, y):
        pygame.draw.rect(surface, BLUE, [x, y, SQUARE_SIZE, SQUARE_SIZE])
        pygame.draw.polygon(surface, FOREGROUND, [
            [x + SQUARE_SIZE, y + SQUARE_SIZE // 2],
            [x + SQUARE_SIZE - 12, y + 10],
            [x + SQUARE_SIZE - 12, y + SQUARE_SIZE - 10],
        ])

    def draw_on_map(self, surface):
        if self.direction == UP:
            self.draw_up(surface, self.x, self.y)
        elif self.direction == DOWN:
            self.draw_down(surface, self.x, self.y)
        elif self.direction == LEFT:
            self.draw_left(surface, self.x, self.y)
        elif self.direction == RIGHT:
            self.draw_right(surface, self.x, self.y)

    def draw_in_battle(self, surface):
        # In battle the player always faces right, toward the enemy.
        # You can replace this with your own custom battle drawing.
        x, y = PLAYER_BATTLE_POS
        self.draw_right(surface, x, y)

    # ----- EDIT ME! Draw the attack animation. -----
    # This is called every frame while the attack is playing out.
    # "progress" goes from 0.0 (just started) to 1.0 (finished), so
    # you can use it to move things over time.
    def do_attack_animation(self, surface, progress):
        px, py = PLAYER_BATTLE_POS
        ex, ey = ENEMY_BATTLE_POS
        # A simple "sword slash": a line that grows from the player
        # toward the enemy as progress goes from 0 to 1.
        end_x = px + (ex - px) * progress
        end_y = py + (ey - py) * progress
        pygame.draw.line(surface, FOREGROUND, [px, py], [end_x, end_y], 6)

    # ----- EDIT ME! Draw the magic animation. -----
    # Only used after the player has found the treasure.
    def do_magic_animation(self, surface, progress):
        ex, ey = ENEMY_BATTLE_POS
        radius = int(60 * progress)
        pygame.draw.circle(surface, PURPLE, [ex, ey], radius, 4)


##########################################################################
#  The Enemy -- also an OBJECT with its own hp/attack/defense.
##########################################################################
class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.hp = 20
        self.max_hp = 20
        self.attack = 5
        self.defense = 1

    def get_rect(self):
        return pygame.Rect(self.x, self.y, SQUARE_SIZE, SQUARE_SIZE)

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    def reset(self):
        self.x = ENEMY_START_X
        self.y = ENEMY_START_Y
        self.hp = self.max_hp

    def move_to_random_spot(self):
        # Used when the player runs from a battle, so the enemy isn't
        # just sitting on top of the player.
        self.x = random.randint(BORDER_THICKNESS, WIDTH - BORDER_THICKNESS - SQUARE_SIZE)
        self.y = random.randint(BORDER_THICKNESS, HEIGHT - BORDER_THICKNESS - SQUARE_SIZE)

    def draw_on_map(self, surface):
        pygame.draw.rect(surface, RED, [self.x, self.y, SQUARE_SIZE, SQUARE_SIZE])

    def draw_in_battle(self, surface):
        x, y = ENEMY_BATTLE_POS
        pygame.draw.rect(surface, RED, [x, y, SQUARE_SIZE * 2, SQUARE_SIZE * 2])

    # ----- EDIT ME! Called once every second while the enemy is -----
    # walking around the map. Right now the enemy doesn't move at all.
    #
    # Ideas to try:
    #   - move one step toward the player (player.x, player.y)
    #   - move in a random direction
    #   - walk back and forth
    def move(self, player):
        pass

    # ----- EDIT ME! Draw the enemy's attack animation. -----
    def do_attack_animation(self, surface, progress):
        ex, ey = ENEMY_BATTLE_POS
        px, py = PLAYER_BATTLE_POS
        start_x = ex + (px - ex) * progress
        start_y = ey + (py - ey) * progress
        pygame.draw.circle(surface, FOREGROUND, [int(start_x), int(start_y)], 8)


# A custom event that fires every 10 miniseconds.
# This is used to handle the timer for animations and enemy movement.
ENEMY_MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ENEMY_MOVE_EVENT, 10)


##############################################################################3
#
# Draw the Map
#
##############################################################################3

def draw_map(surface, player, enemy):
    surface.fill(BACKGROUND)
    draw_treasure(surface)
    enemy.draw_on_map(surface)
    player.draw_on_map(surface)
    draw_border(surface)
    show_instructions(surface)
    if player.has_treasure:
        font = pygame.font.SysFont(None, 24)
        label = font.render("You have the treasure! Magic unlocked.", True, FOREGROUND)
        surface.blit(label, (20, 20))



def draw_border(surface):
    pygame.draw.rect(surface, GREEN, [0, 0, WIDTH, HEIGHT], BORDER_THICKNESS)


def draw_treasure(surface):
    pygame.draw.rect(surface, YELLOW, [TREASURE_X, TREASURE_Y, SQUARE_SIZE, SQUARE_SIZE])


def show_instructions(surface):
    font = pygame.font.SysFont(None, 24)
    label = font.render("Arrows or WASD to move", True, FOREGROUND)
    surface.blit(label, (20, HEIGHT - 30))


def show_message(surface, text):
    font = pygame.font.SysFont(None, 80)
    label = font.render(text, True, FOREGROUND)
    rect = label.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    surface.blit(label, rect)


##############################################################################3
#
# Draw the Battle Screen
#
##############################################################################3

def draw_hp_bar(surface, x, y, hp, max_hp):
    bar_width = 150
    bar_height = 18
    pygame.draw.rect(surface, FOREGROUND, [x, y, bar_width, bar_height], 2)
    fill_width = int(bar_width * hp / max_hp)
    pygame.draw.rect(surface, RED, [x, y, fill_width, bar_height])


def calculate_damage(attacker_attack, defender_defense):
    damage = attacker_attack - defender_defense
    if damage < 1:
        damage = 1
    return damage


def draw_battle_screen(surface, player, enemy, battle_phase, battle_message, animation_timer):
    surface.fill(DARK_BLUE)

    player.draw_in_battle(surface)
    if enemy.is_alive():
        enemy.draw_in_battle(surface)

    font = pygame.font.SysFont(None, 28)

    px, py = PLAYER_BATTLE_POS
    surface.blit(font.render("Player", True, FOREGROUND), (px, py - 60))
    draw_hp_bar(surface, px, py - 35, player.hp, player.max_hp)

    ex, ey = ENEMY_BATTLE_POS
    surface.blit(font.render("Enemy", True, FOREGROUND), (ex, ey - 30))
    draw_hp_bar(surface, ex, ey - 55, enemy.hp, enemy.max_hp)

    # Check which part of the battle we're in

    # player's attack animation
    if battle_phase == PLAYER_ATTACK_ANIM:
        progress = animation_timer / ANIMATION_FRAMES
        player.do_attack_animation(surface, progress)

    # player's magic animation
    elif battle_phase == PLAYER_MAGIC_ANIM:
        progress = animation_timer / ANIMATION_FRAMES
        player.do_magic_animation(surface, progress)

    # enemy's attack animation magic animation
    elif battle_phase == ENEMY_ATTACK_ANIM:
        progress = animation_timer / ANIMATION_FRAMES
        enemy.do_attack_animation(surface, progress)

    # default: show the player the menu
    elif battle_phase == MENU:
        menu_font = pygame.font.SysFont(None, 32)
        options = "A = Attack   R = Run"
        if player.has_treasure:
            options = "A = Attack   M = Magic   R = Run"
        label = menu_font.render(options, True, FOREGROUND)
        surface.blit(label, (40, HEIGHT - 60))

    # The attack finished, tell the player to press space.
    elif battle_phase == MESSAGE:
        menu_font = pygame.font.SysFont(None, 32)
        label = menu_font.render(battle_message + "   (press SPACE)", True, FOREGROUND)
        surface.blit(label, (40, HEIGHT - 60))

##########################################################################
#  The Game -- holds all of the state needed to make the game run.
#   * whose turn it is
#   * what's on screen
#   * player/enemy objects
##########################################################################
class Game:
    def __init__(self):
        self.player = Player(WIDTH // 2, HEIGHT // 2)
        self.enemy = Enemy(ENEMY_START_X, ENEMY_START_Y)

        self.state = MAP

        self.battle_phase = MENU
        self.battle_message = ""
        self.animation_timer = 0


    def start_battle(self):
        self.state = BATTLE
        self.battle_phase = MENU

    # specifically for timer or battle events
    # movement isn't handled here, because we want the player
    # to update their movement every frame while the key is pressed down.
    def handle_event(self, event):

        # The timer fired, so move the enemy
        if event.type == ENEMY_MOVE_EVENT and self.state == MAP:
            self.enemy.move(self.player)

        # Handle the player pressing 'a' 'm' or 'r' in the menu in a battle
        #  a -> start attack animation
        #  m -> start magic animation
        #  r -> run away
        elif event.type == pygame.KEYDOWN and self.state == BATTLE and self.battle_phase == MENU:
            if event.key == pygame.K_a:
                self.battle_phase = PLAYER_ATTACK_ANIM
                self.animation_timer = 0
            elif event.key == pygame.K_m and self.player.has_treasure:
                self.battle_phase = PLAYER_MAGIC_ANIM
                self.animation_timer = 0
            elif event.key == pygame.K_r:
                # send the enemy somewhere else so it isn't just sitting
                # on top of us.
                self.enemy.move_to_random_spot()
                self.state = MAP

        # We're in the battle menu, but we have the press space to continue message.
        #   space -> return to menuA
        # if the enemy dies, the put the victory screen.
        elif event.type == pygame.KEYDOWN and self.state == BATTLE and self.battle_phase == MESSAGE:
            if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                if not self.enemy.is_alive():
                    if self.player.has_treasure:
                        self.state = YOU_WIN
                    else:
                        self.enemy.reset()
                        self.state = MAP
                elif not self.player.is_alive():
                    self.state = GAME_OVER
                else:
                    self.battle_phase = MENU

    def update(self):
        if self.state == MAP:
            self.update_map()
        elif self.state == BATTLE:
            self.update_battle()

    def update_map(self):

        keys = pygame.key.get_pressed()
        # Moving only changes x/y. It does NOT change player.direction.
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.player.y += PLAYER_SPEED
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player.x += PLAYER_SPEED

        self.player.x = max(BORDER_THICKNESS, min(self.player.x, WIDTH - BORDER_THICKNESS - SQUARE_SIZE))
        self.player.y = max(BORDER_THICKNESS, min(self.player.y, HEIGHT - BORDER_THICKNESS - SQUARE_SIZE))

        treasure_rect = pygame.Rect(TREASURE_X, TREASURE_Y, SQUARE_SIZE, SQUARE_SIZE)
        if self.player.get_rect().colliderect(treasure_rect):
            self.player.has_treasure = True

        if self.enemy.is_alive() and self.player.get_rect().colliderect(self.enemy.get_rect()):
            self.start_battle()

    def update_battle(self):
        # If we're in the middle of an animation
        if self.battle_phase in [PLAYER_ATTACK_ANIM, PLAYER_MAGIC_ANIM]:
            self.animation_timer += 1

            #we just finished, so calculate the damage.
            if self.animation_timer >= ANIMATION_FRAMES:
                damage = calculate_damage(self.player.attack, self.enemy.defense)
                self.battle_message = f"You attack for {damage} damage!"

                # we used magic, recalculate the damage
                if self.battle_phase == PLAYER_MAGIC_ANIM:
                    self.battle_message = f"You cast magic for {damage} damage!"
                    damage = calculate_damage(self.player.magic, self.enemy.defense)

                self.enemy.take_damage(damage)

                if not self.enemy.is_alive():
                    self.battle_message = "You Win!"
                    self.battle_phase = MESSAGE
                else:
                    self.battle_phase = ENEMY_ATTACK_ANIM
                    self.animation_timer = 0

        elif self.battle_phase == ENEMY_ATTACK_ANIM:
            self.animation_timer += 1
            if self.animation_timer >= ANIMATION_FRAMES:
                damage = calculate_damage(self.enemy.attack, self.player.defense)
                self.player.take_damage(damage)
                self.battle_message = f"Enemy attacks for {damage} damage!"
                self.battle_phase = MESSAGE
                if not self.player.is_alive():
                    self.battle_message = "Game Over!"

    def draw(self, surface):
        if self.state == MAP:
            draw_map(surface, self.player, self.enemy)
        elif self.state == BATTLE:
            draw_battle_screen(surface, self.player, self.enemy, self.battle_phase,
                                self.battle_message, self.animation_timer)
        elif self.state == GAME_OVER:
            surface.fill(BACKGROUND)
            show_message(surface, "Game Over!")
        elif self.state == YOU_WIN:
            surface.fill(DARK_GREEN)
            show_message(surface, "You Win!")


def main():
    game = Game()
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_event(event)

        game.update()
        game.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


main()
