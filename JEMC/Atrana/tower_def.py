import math
from datetime import datetime, timedelta

import pygame

pygame.init()

WIDTH = 1920
HEIGHT = 1080
FPS = 60
BG_COLOR = (69, 69, 69)

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
pygame.display.set_caption("Glory to Atrana")
clock = pygame.time.Clock()
is_running = True
is_fullscreen = True
dt = 0

xSpeed = []
ySpeed = []


font = pygame.font.Font(None, 36)
currency = 5
currency_display = font.render(f"You have {currency} AZN", True, "white")
currency_display_rect = currency_display.get_rect()
currency_display_rect.center = (screen.width / 2, screen.height / 2)
POLUCHKA = pygame.event.custom_type()
POLUCHKA_INTERVAL = 500
pygame.time.set_timer(POLUCHKA, POLUCHKA_INTERVAL)
sentries = []
shoot = False

FIRE_SPEED = 1000
BULLET_SPEED = 1500
BULLET_HITBOX = 25
BULLET_RADIUS = 5
MANN_RADIUS = 15
MANN_SPEED = 300

SENTRY_SIDE_LENGTH = 100
sentry_base_image = pygame.image.load("media/sentry-base.png").convert_alpha()
sentry_base_image = pygame.transform.scale(
    sentry_base_image, (SENTRY_SIDE_LENGTH, SENTRY_SIDE_LENGTH)
)
sentry_trunk_image = pygame.image.load("media/sentry-trunk.png").convert_alpha()
sentry_trunk_image = pygame.transform.scale(
    sentry_trunk_image, (SENTRY_SIDE_LENGTH, SENTRY_SIDE_LENGTH)
)


class Sentry:
    def __init__(self, pos, bullets, last_shoot_time):
        self.pos = pos
        self.bullets = bullets
        self.last_shoot_time = last_shoot_time
        self.trunk_angle = 0


class Bullet:
    def __init__(self, pos, target, birth_time, mother, xStep, yStep):
        self.pos = pos
        self.target = target
        self.birth_time = birth_time
        self.mother = mother
        self.xStep = xStep
        self.yStep = yStep


def put_a_sentry_here(pos):
    sentry = Sentry(pos, [], datetime.now() - timedelta(milliseconds=FIRE_SPEED))
    sentries.append(sentry)


MANN_COMING = pygame.event.custom_type()
MANN_COMING_INTERVAL = 2000
pygame.time.set_timer(MANN_COMING, MANN_COMING_INTERVAL)
manns = []
iddqd = 0


class Mann:
    def __init__(self, pos, speed, health, id):
        self.pos = pos
        self.speed = speed
        self.health = health
        self.id = id


def distance(sentry, mann):
    return math.sqrt(
        (sentry.pos[0] - mann.pos[0]) ** 2 + (sentry.pos[1] - mann.pos[1]) ** 2
    )


while is_running:
    screen.fill(BG_COLOR)
    pygame.draw.line(
        screen, "bisque4", (0, screen.height / 2), (screen.width, screen.height / 2), 50
    )

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False
            break
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                is_fullscreen = not is_fullscreen
                if is_fullscreen:
                    screen = pygame.display.set_mode(
                        (WIDTH, HEIGHT), pygame.FULLSCREEN | pygame.SCALED
                    )
                else:
                    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
        if event.type == POLUCHKA:
            currency += 1
            currency_display = font.render(f"You have {currency} AZN", True, "white")
        if event.type == pygame.MOUSEBUTTONDOWN:
            if currency > 5:
                put_a_sentry_here(pos=event.pos)
                currency -= 5
        if event.type == MANN_COMING:
            iddqd += 1
            mann = Mann((-50, screen.height / 2), MANN_SPEED, 10, iddqd)
            manns.append(mann)

    for s in sentries:
        target = None
        if len(manns) > 0:
            min_mann = manns[0]
            for m in manns:
                if distance(s, m) < distance(s, min_mann):
                    min_mann = m
            shoot = True
            target = min_mann

        if shoot and target:
            now = datetime.now()
            if (now - s.last_shoot_time).total_seconds() > FIRE_SPEED / 1000:
                s.bullets.append(Bullet(s.pos, target, now, s, 0, 0))
                s.last_shoot_time = now
            shoot = False

        for b in s.bullets:
            pygame.draw.circle(screen, "black", b.pos, BULLET_RADIUS)

            xDiff_Sentry_Mann = b.target.pos[0] - s.pos[0]
            yDiff_Sentry_Mann = b.target.pos[1] - s.pos[1]
            Distance_Sentry_Mann = math.sqrt(
                (xDiff_Sentry_Mann**2) + (yDiff_Sentry_Mann**2)
            )

            tangens = xDiff_Sentry_Mann / yDiff_Sentry_Mann
            abs_rad = math.atan(tangens)
            rad = abs_rad if yDiff_Sentry_Mann > 0 else math.pi + abs_rad
            s.trunk_angle = math.degrees(rad)

            xStep = BULLET_SPEED * (xDiff_Sentry_Mann / Distance_Sentry_Mann)
            yStep = BULLET_SPEED * (yDiff_Sentry_Mann / Distance_Sentry_Mann)

            b.xStep = xStep if b.xStep == 0 else b.xStep
            b.yStep = yStep if b.yStep == 0 else b.yStep
            b.pos = (
                b.pos[0] + dt * b.xStep,
                b.pos[1] + dt * b.yStep,
            )

            #! IF GAME BECOMES POPULAR ON STEAM OPTIMIZE THE FPS EATING DUMP HERE
            for m in manns:
                xDiff_Bullet_Mann = m.pos[0] - b.pos[0]
                yDiff_Bullet_Mann = m.pos[1] - b.pos[1]
                Distance_Bullet_Mann = math.sqrt(
                    (xDiff_Bullet_Mann**2) + (yDiff_Bullet_Mann**2)
                )

                if Distance_Bullet_Mann <= MANN_RADIUS + BULLET_HITBOX:
                    s.bullets.remove(b)
                    manns.remove(m)
        base_rect = sentry_base_image.get_rect(center=s.pos)
        screen.blit(sentry_base_image, base_rect.topleft)
        trunk_rotated = pygame.transform.rotate(sentry_trunk_image, s.trunk_angle)
        trunk_rect = trunk_rotated.get_rect(center=s.pos)
        screen.blit(
            trunk_rotated,
            trunk_rect.topleft,
        )

    for m in manns:
        pygame.draw.circle(screen, "brown4", m.pos, MANN_RADIUS)
        m.pos = (m.pos[0] + m.speed * dt, m.pos[1])
        if m.pos[0] > screen.width + 25:
            manns.remove(m)

    screen.blit(currency_display, currency_display_rect)
    pygame.display.flip()
    dt = clock.tick(60) / 1000


pygame.quit()
