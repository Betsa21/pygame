import pygame

BLANCO = (255, 255, 255) 

NEGRO = (0, 0, 0) 

ROJO = (255, 0, 0) 

VERDE = (0, 255, 0) 

AZUL = (0, 0, 255) 

pygame.init()
pantalla = pygame.display.set_mode((800,600))

pygame.display.set_caption("Mi primer juego con Pygame") 

ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    
    imagen = pygame.image.load("navesinfondo.png")
    fondo = pygame.image.load("fondogalaxia.jpg")
    imagen = pygame.transform.scale(imagen,(180,180))
    fondo = pygame.transform.scale(fondo,(800,600))
    



    ##pantalla.fill (BLANCO)
    pantalla.blit (fondo, (0, 0))
    pantalla.blit (imagen, (250,250))
    #pygame.draw.rect(pantalla, (0, 255, 0), (100, 100, 200, 150))
    #pygame.draw.circle(pantalla, (255, 0, 0), (400, 300), 50) 
    pygame.display.update()



pygame.quit()