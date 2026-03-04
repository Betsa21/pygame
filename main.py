import pygame
import sys
from enemy import Enemy
from player import Player

# CONFIGURACIÓN INICIAL
def main():
    pygame.init()
    ANCHO, ALTO = 800, 600
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Space Shooter")
    reloj = pygame.time.Clock()

    # ESTADOS
    ESTADO_MENU = 0
    ESTADO_JUEGO = 1
    ESTADO_PAUSA = 2
    estado_actual = ESTADO_MENU

    # COLORES
    BLANCO = (255, 255, 255)
    AMARILLO = (255, 255, 0)

    fuente_titulo = pygame.font.Font("Butterpop.ttf", 64)
    fuente_texto = pygame.font.Font("Butterpop.ttf", 32)

    # IMÁGENES
    fondo_menu = pygame.transform.scale(pygame.image.load("fondo_menu.jpg"), (ANCHO, ALTO))
    fondo_juego = pygame.transform.scale(pygame.image.load("fondogalaxia.jpg"), (ANCHO, ALTO))
    img_jugador = pygame.transform.scale(pygame.image.load("navesinfondo.png"), (70, 70))
    img_enemigo = pygame.transform.scale(pygame.image.load("NaveEnemiga.png"), (40, 40))

    # SONIDOS
    pygame.mixer.music.load("musica.mp3")
    sonido_movimiento = pygame.mixer.Sound("salto.mp3")
    sonido_colision = pygame.mixer.Sound("colision.mp3")

    # OBJETOS
    jugador = Player(350, 500, 5, img_jugador, ANCHO, ALTO)
    enemigos = [Enemy(ANCHO, ALTO, img_enemigo) for _ in range(3)]
    puntuacion = 0

    # EVENTO NUEVO ENEMIGO
    EVENTO_NUEVO_ENEMIGO = pygame.USEREVENT + 1
    pygame.time.set_timer(EVENTO_NUEVO_ENEMIGO, 10000)

    superficie_pausa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    superficie_pausa.fill((0, 0, 0, 180))

    pygame.mixer.music.play(-1)

    ejecutando = True
    while ejecutando:
        reloj.tick(60)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

            if evento.type == pygame.KEYDOWN:
                if estado_actual == ESTADO_MENU:
                    if evento.key == pygame.K_SPACE:
                        estado_actual = ESTADO_JUEGO

                elif estado_actual == ESTADO_JUEGO:
                    if evento.key == pygame.K_p:
                        estado_actual = ESTADO_PAUSA
                        pygame.mixer.music.pause()

                elif estado_actual == ESTADO_PAUSA:
                    if evento.key == pygame.K_p:
                        estado_actual = ESTADO_JUEGO
                        pygame.mixer.music.unpause()
                    if evento.key == pygame.K_m:
                        estado_actual = ESTADO_MENU
                        puntuacion = 0
                        jugador = Player(350, 500, 5, img_jugador, ANCHO, ALTO)

            if evento.type == EVENTO_NUEVO_ENEMIGO and estado_actual == ESTADO_JUEGO:
                enemigos.append(Enemy(ANCHO, ALTO, img_enemigo))

        if estado_actual == ESTADO_MENU:
            pantalla.blit(fondo_menu, (0, 0))
            txt_t = fuente_titulo.render("SPACE ADVENTURE", True, AMARILLO)
            txt_i = fuente_texto.render("ESPACIO para jugar", True, BLANCO)
            pantalla.blit(txt_t, (ANCHO//2 - 250, 200))
            pantalla.blit(txt_i, (ANCHO//2 - 130, 350))

        elif estado_actual == ESTADO_JUEGO or estado_actual == ESTADO_PAUSA:
            pantalla.blit(fondo_juego, (0, 0))

            jugador.draw(pantalla)

            for e in enemigos:
                e.draw(pantalla)

            texto_puntos = fuente_texto.render(f"Puntos: {puntuacion}", True, AMARILLO)
            pantalla.blit(texto_puntos, (10, 10))

            if estado_actual == ESTADO_JUEGO:
                teclas = pygame.key.get_pressed()
                jugador.move(teclas)

                rect_jugador = jugador.get_rect()

                for e in enemigos:
                    e.move()
                    rect_e = pygame.Rect(e.x, e.y, e.size, e.size)
                    if rect_jugador.colliderect(rect_e):
                        sonido_colision.play()
                        puntuacion += 10
                        e.reset_pos()

            if estado_actual == ESTADO_PAUSA:
                pantalla.blit(superficie_pausa, (0, 0))
                txt_pausa = fuente_titulo.render("PAUSA", True, BLANCO)
                pantalla.blit(txt_pausa, (ANCHO//2 - 100, 200))

        pygame.display.flip()

    pygame.quit()
    sys.exit()
    
if __name__ == "__main__":
    main()