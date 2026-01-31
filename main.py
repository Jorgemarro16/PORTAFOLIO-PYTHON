import pygame
import random
import math
from pygame import mixer

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("EL jueguito Espacial")
icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

mixer.music.load('MusicaFondo.mp3')
mixer.music.set_volume(0.8)
mixer.music.play(-1)

fondo = pygame.image.load("Fondo.jpg")

img_jugador = pygame.image.load("cohete.png")

jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0

img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8

img_bala = pygame.image.load('bala.png')
bala_x = 0
bala_y = 500
bala_x_cambio = 0
bala_y_cambio = 3
bala_visible =  False

def dispara_bala(x,y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala, (x + 16, y + 10))

for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load('enemigo.png'))
    enemigo_x.append(random.randint(0, 736))
    enemigo_y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.5)
    enemigo_y_cambio.append(50)

def enemigo(x, y, ene):
    pantalla.blit(img_enemigo[ene], (x, y))


def jugador(x,y):
    pantalla.blit(img_jugador,(x, y))

def hay_colision(x_1,y_1,x_2,y_2):
    distancia = math.sqrt(x_1 - x_2)**2 + (y_1 - y_2)**2

    if distancia <= 27:
        return True
    else:
        return False

se_ejecuta = True

while se_ejecuta:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio -= 1
            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio += 1

        if evento.type == pygame.K_SPACE:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    jugador_x += jugador_x_cambio

    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    pantalla.blit(fondo, (0,0))

    for e in range(cantidad_enemigos):
        enemigo_x[e] += enemigo_x_cambio[e]

        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.5
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.5
            enemigo_y[e] += enemigo_y_cambio[e]

        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision:
            bala_y = 500
            bala_visible = False
            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        enemigo(enemigo_x[e],enemigo_y[e], e)

    if bala_y <= -64:
        bala_y = 500
        bala_visible = False

    if bala_visible:
        dispara_bala(bala_x,bala_y)
        bala_y -= bala_y_cambio

    jugador(jugador_x,jugador_y)

    pygame.display.update()