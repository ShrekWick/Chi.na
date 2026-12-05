# region extensions

import math
import os

import pygame
from pygame.typing import SequenceLike

# endregion extensions

# region grundlagen

#! Author = "Emil Maharramov"

pygame.init()

pygame.mixer.init()
pygame.mixer.music.load(os.path.join("media", "star-theme.mp3"))
pygame.mixer.music.set_volume(1)
pygame.mixer.music.play(-1)

resolution_x = 1280
resolution_y = 720
screen = pygame.display.set_mode((resolution_x, resolution_y))
clock = pygame.time.Clock()
running = True

dt = 0
pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

class cheat:
    def __init__(self, seq):
        self.sequence = seq
        nextkey = seq[0]
    count = 0
    other = 0
    first = 0
    keys = pygame.key.get_pressed()
    block = False
    active = False
    

konami = cheat([
        pygame.K_UP,
        pygame.K_UP,
        pygame.K_DOWN,
        pygame.K_DOWN,
        pygame.K_LEFT,
        pygame.K_RIGHT,
        pygame.K_LEFT,
        pygame.K_RIGHT,
        pygame.K_b,
        pygame.K_a,
    ])

def cheatcheck(cheatname):
    if event.type == pygame.KEYDOWN and event.key == cheatname.nextkey:
        cheatname.block = False
    if (
        event.type == pygame.KEYDOWN
        and event.key != cheatname.nextkey
        and event.key == cheatname.sequence[0]
        and cheatname.count == cheatname.other
    ):
        cheatname.count = cheatname.other
    elif event.type == pygame.KEYDOWN and event.key != cheatname.nextkey:
        cheatname.count = 0
    elif (
        not cheatname.block
        and event.type == pygame.KEYDOWN
        and event.key != cheatname.nextkey
    ):
        cheatname.count = 0



    cheatname.first = cheatname.sequence[0]
    for x in cheatname.sequence:
        if x != cheatname.first:
            other_konami = cheatname.sequence.index(x)
            break

    if konami >= len(konami_sequence):
        break
    else:
        next_key_konami = konami_sequence[konami]

    if konami_keys[next_key_konami] and not block_konami:
        block_konami = True
        konami += 1

    if konami == len(konami_sequence):
        cheat_konami = True





konami = 0
other_konami = 0
block_konami = False
cheat_konami = False

returnal = 0
other_returnal = 0
block_returnal = False
cheat_returnal = False

# endregion grundlagen

# region functions

# ? uncomment 4 below

func_x_max = 40
func_y_max = 35
ratio_x = screen.width / func_x_max
ratio_y = screen.height / func_y_max


def travushka(x1, y1, x2, y2):
    return pygame.draw.line(screen, "green", (x1, y1), (x2, y2), 1)


def pathmaker(x1, y1, x2, y2):
    return pygame.draw.line(screen, "brown", (x1, y1), (x2, y2), 50)


def path_f1(x):
    return math.floor((0.1196 * x**3) - (1.2048 * x**2) + (2.7896 * x) + 1.9058)


def path_f2(x):
    return math.floor((-0.0729 * x**3) + (1.1875 * x**2) - (6.8333 * x) + 25)


def path_f3(x):
    return math.floor((0.0002 * x**4) - (0.0083 * x**3) + (0.1030 * x**2) - (0.4324 * x) + 18.5110)


def path_f4(x):
    return math.floor(
        (-0.00004 * x**5)
        + (0.0031 * x**4)
        - (0.0983 * x**3)
        + (1.2259 * x**2)
        - (4.9379 * x)
        + 28.17)


# endregion functions

# region do not remove

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == next_key_konami:
            block_konami = False
        if (
            event.type == pygame.KEYDOWN
            and event.key != next_key_konami
            and event.key == konami_sequence[0]
            and konami == other_konami
        ):
            konami = other_konami
        elif event.type == pygame.KEYDOWN and event.key != next_key_konami:
            konami = 0
        elif (
            not block_konami
            and event.type == pygame.KEYDOWN
            and event.key != next_key_konami
        ):
            konami = 0

        if event.type == pygame.KEYDOWN and event.key == next_key_returnal:
            block_returnal = False
        if (
            event.type == pygame.KEYDOWN
            and event.key != next_key_returnal
            and event.key == returnal_sequence[0]
            and returnal == other_returnal
        ):
            returnal = other_returnal
        elif event.type == pygame.KEYDOWN and event.key != next_key_returnal:
            returnal = 0
        elif (
            not block_returnal
            and event.type == pygame.KEYDOWN
            and event.key != next_key_returnal
        ):
            returnal = 0

    # endregion do not remove

    # region sharvnutrikotorogobilkvadratskajdoystoronikotorogolejalkonus

    screen.fill("light blue")

    for x in range(0, 1280):
        travushka(x, 720 - math.sin(x) * 40, x + 1, 720 - math.sin(x + 1) * 40)

    mann_secret = pygame.image.load(os.path.join("media", "mann.png"))

    mann_orig = pygame.image.load(os.path.join("media", "mann-orig.png"))

    if cheat_konami:
        pygame.mixer.music.unpause()
        skin = mann_secret
    else:
        pygame.mixer.music.pause()
        skin = mann_orig

    skin = pygame.transform.scale(skin, (160, 160))

    player = skin.get_rect()
    player.x = pos.x
    player.y = pos.y

    # screen.blit(skin,(0,0))

    screen.blit(skin, player)

    # pygame.draw.circle(screen, "gold", pos, 40)
    # pygame.draw.polygon(
    #     screen,
    #     "navy blue",
    #     [(pos.x - 40, pos.y - 40), (pos.x, pos.y - 80), (pos.x + 40, pos.y - 40)],
    # )
    # pygame.draw.polygon(
    #     screen,
    #     "salmon",
    #     [(pos.x - 40, pos.y - 40), (pos.x - 80, pos.y), (pos.x - 40, pos.y + 40)],
    # )
    # pygame.draw.polygon(
    #     screen,
    #     "light green",
    #     [(pos.x + 40, pos.y + 40), (pos.x + 80, pos.y), (pos.x + 40, pos.y - 40)],
    # )
    # pygame.draw.polygon(
    #     screen,
    #     "light blue",
    #     [(pos.x - 40, pos.y + 40), (pos.x, pos.y + 80), (pos.x + 40, pos.y + 40)],
    # )

    # endregion sharvnutrikotorogobilkvadratskajdoystoronikotorogolejalkonus

    # region 10pixellongroad

    # ? uncomment 2 below

    # for x in range (0,800):
    #     pathmaker(x,path_f1(x),x+1,path_f1(x+1))

    

    for x in range(0, 8):
        pathmaker(
            x * ratio_x,
            path_f1(x) * ratio_y,
            (x + 1) * ratio_x,
            (path_f1(x + 1) * ratio_y),
        )

    for x in range(0, 8):
        pathmaker(
            x * ratio_x,
            path_f2(x) * ratio_y,
            (x + 1) * ratio_x,
            (path_f2(x + 1) * ratio_y),
        )

    for x in range(0, 35):
        pathmaker(
            x * ratio_x,
            path_f3(x) * ratio_y,
            (x + 1) * ratio_x,
            (path_f3(x + 1) * ratio_y),
        )

    for x in range(0, 35):
        pathmaker(
            x * ratio_x,
            path_f4(x) * ratio_y,
            (x + 1) * ratio_x,
            (path_f4(x + 1) * ratio_y),
        )

    # for x in range (0,math.floor(8*ratio_x)):
    #     pathmaker(x,(path_f1(x)/ratio_x)*ratio_y,(x+1),(path_f1(x+1)/ratio_x)*ratio_y)

    # for x in range (0,math.floor(8*ratio_x)):
    #    pathmaker(x,(path_f2(x)/ratio_x)*ratio_y,(x+1),(path_f2(x+1)/ratio_x)*ratio_y)

    # for x in range (0,math.floor(35*ratio_x)):
    #     pathmaker(x,(path_f3(x)/ratio_x)*ratio_y,(x+1),(path_f3(x+1)/ratio_x)*ratio_y)

    # for x in range (0,math.floor(35*ratio_x)):
    #     pathmaker(x,(path_f4(x)/ratio_x)*ratio_y,(x+1),(path_f4(x+1)/ratio_x)*ratio_y)

    # endregion 10pixellongroad

    #! DRAWINGS BEFORE THIS

    # region spoontamer

    pygame.display.flip()

    dt = clock.tick(60) / 1000

    # endregion spoontamer

    #! MOVEMENT AFTER THIS

    # region iliketomoveitmoveit

    keys = pygame.key.get_pressed()

    if cheat_konami:
        speed = 2000
    else:
        speed = 300

    if keys[pygame.K_UP]:
        pos.y -= speed * dt
    if keys[pygame.K_DOWN]:
        pos.y += speed * dt
    if keys[pygame.K_LEFT]:
        pos.x -= speed * dt
    if keys[pygame.K_RIGHT]:
        pos.x += speed * dt

    if keys[pygame.K_x]:
        cheat_konami = False
        konami = 0

    if cheat_returnal:
        pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
        cheat_returnal = False

    # endregion iliketomoveitmoveit

    # region pussycat

    konami_keys = pygame.key.get_pressed()
    konami_sequence = [
        pygame.K_UP,
        pygame.K_UP,
        pygame.K_DOWN,
        pygame.K_DOWN,
        pygame.K_LEFT,
        pygame.K_RIGHT,
        pygame.K_LEFT,
        pygame.K_RIGHT,
        pygame.K_b,
        pygame.K_a,
    ]

    first_konami = konami_sequence[0]
    for x in konami_sequence:
        if x != first_konami:
            other_konami = konami_sequence.index(x)
            break

    if konami >= len(konami_sequence):
        continue
    else:
        next_key_konami = konami_sequence[konami]

    if konami_keys[next_key_konami] and not block_konami:
        block_konami = True
        konami += 1

    if konami == len(konami_sequence):
        cheat_konami = True

    # endregion pussycat

    # region retrieve

    returnal_keys = pygame.key.get_pressed()
    returnal_sequence = [
        pygame.K_r,
        pygame.K_e,
        pygame.K_t,
        pygame.K_u,
        pygame.K_r,
        pygame.K_n,
    ]

    first_returnal = returnal_sequence[0]
    for x in returnal_sequence:
        if x != first_returnal:
            other_returnal = returnal_sequence.index(x)
            break

    if returnal >= len(returnal_sequence):
        continue
    else:
        next_key_returnal = returnal_sequence[returnal]

    if returnal_keys[next_key_returnal] and not block_returnal:
        block_returnal = True
        returnal += 1

    if returnal == len(returnal_sequence):
        cheat_returnal = True

    # endregion retrieve

# region end

pygame.quit()

# endregion end
