import random
import pgzrun
from models import *


WIDTH = 700
HEIGHT = 600
BLUE = (0, 0, 155)


box_game = Rect((200, 150), (300, 50))
box_sounds = Rect((200, 250), (300, 50))
box_exit = Rect((200, 350), (300, 50))

state = "menu"

hero = Player(100, 100)
player = Actor(hero.image)
player.pos = (100, 100)

exit_portal = Actor("arrival")
exit_portal.pos = (690, 300)

enemies = []
monsters = []

sounds_enabled = True
music_enabled = True

music.set_volume(0.1)
music.play("jingles2")


def create_enemies():
    attempts = 0

    while len(monsters) < 5 and attempts < 100:
        valid_position = True

        x = random.randint(200, 600)
        y = random.randint(100, 450)

        for enemy in enemies:
            distance = ((x - enemy.x) ** 2 + (y - enemy.y) ** 2) ** 0.5
            if distance < 100:
                valid_position = False
                break

        if valid_position:
            monster = Actor("monster0079", (x, y))
            enemy_instance = Enemy(x, y)
            monsters.append(monster)
            enemies.append(enemy_instance)

        attempts += 1


create_enemies()


def draw():
    if state == "game":
        draw_game()

    if state == "menu":
        draw_menu()

    if state == "gameover":
        draw_game_over()


def draw_menu():
    screen.fill("blue")
    screen.draw.filled_rect(box_game, BLUE)
    screen.draw.filled_rect(box_sounds, BLUE)
    screen.draw.filled_rect(box_exit, BLUE)

    screen.draw.text(
        "MENU",
        center=(WIDTH // 2, 100),
        fontsize=60,
        color="white"
    )

    screen.draw.textbox("COMEÇAR O JOGO", box_game)
    screen.draw.textbox(
        "MÚSICA E SONS LIGADOS/DESLIGADOS",
        box_sounds)
    screen.draw.textbox("SAIR DO JOGO", box_exit)


def draw_game_over():
    screen.fill("darkred")

    screen.draw.text(
        "FIM DE JOGO",
        center=(WIDTH // 2, 200),
        fontsize=60,
        color="white"
    )

    screen.draw.text(
        "Pressione SPACE para voltar ao menu",
        center=(WIDTH // 2, 400),
        fontsize=30
    )


def draw_game():
    screen.clear()
    exit_portal.draw()
    player.draw()

    for monster in monsters:
        monster.draw()


def on_key_down(key):
    global state, hero

    if state == "gameover":
        if key == keys.SPACE:
            state = "menu"


def on_mouse_down(pos):
    global state, hero, music_enabled, sounds_enabled

    if state == "game":
        hero.next_x, hero.next_y = pos
        hero.is_moving = True

    if box_game.collidepoint(pos) and state == "menu":
        if sounds_enabled:
            sounds.back003.play()

        hero = Player(100, 100)
        state = "game"

    if box_exit.collidepoint(pos) and state == "menu":
        if sounds_enabled:
            sounds.back003.play()

        exit()

    if box_sounds.collidepoint(pos) and state == "menu":
        if music_enabled:
            music.stop()
            music_enabled = False
            sounds_enabled = False
            sounds.back003.play()
        else:
            music.play("jingles2")
            music_enabled = True
            sounds_enabled = True


def update():
    global state

    if state == "game":
        hero.move()
        hero.stopped()

        player.image = hero.image
        player.x = hero.x
        player.y = hero.y

        for i in range(len(enemies)):
            enemy = enemies[i]
            monster = monsters[i]

            enemy.move()

            monster.image = enemy.image
            monster.x = enemy.x
            monster.y = enemy.y

            if monster.colliderect(player):
                if sounds_enabled:
                    sounds.lose.play()
                state = "gameover"

            if exit_portal.colliderect(player):
                if sounds_enabled:
                    sounds.lose.play()
                state = "menu"


pgzrun.go()