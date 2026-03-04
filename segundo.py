import pygame

pygame.init()
pantalla = pygame.display.set_mode((800,600))

pygame.display.set_caption("Mi primer juego con Pygame") 

#Posición de inicio
x = 100
y = 100
velocidad = 1
ancho = pantalla.get_width()
alto = pantalla.get_height()

ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        x -=velocidad
        if x < 0:
            x = velocidad
        print ("Nueva posición", x)
    if teclas[pygame.K_RIGHT]:
        x += velocidad
        if x > ancho:
            x = ancho
        print ("Nueva posición", x)
    if teclas[pygame.K_UP]:
        y -= velocidad
        if y < 0:
            y = velocidad
        print ("Nueva posición", y)
    if teclas[pygame.K_DOWN]:
        y += velocidad
        if y > alto:
            y = alto
        print ("Nueva posición", y)

     

    

    pantalla.fill ((0,0,0))
    pygame.draw.rect(pantalla, (0, 255, 0), (x, y, 50, 50))

    pygame.display.update()
    

pygame.quit()
    