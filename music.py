import pygame 

pygame.init()

sonido = pygame.mixer.Sound("salto.mp3")
fuente = pygame.font.Font ("Butterpop.ttf",36)
texto = fuente.render("Hola Pygame", True, (255, 255, 255)) 

pantalla = pygame.display.set_mode((800, 600)) 
pygame.display.set_caption("Música")
pygame.mixer.music.load("musica.mp3") 

pygame.mixer.music.play(-1) 

ejecutando = True 
puntos = 0

while ejecutando: 

    for evento in pygame.event.get(): 

        if evento.type == pygame.QUIT:
            ejecutando = False 


    teclas = pygame.key.get_pressed()
    
    if teclas [pygame.K_UP]:
        sonido.play()
        puntos = puntos - 1

    if teclas [pygame.K_DOWN]:
        puntos = puntos + 1
    
    texto = fuente.render(f"Puntos: {puntos}", True, (255,255,255))

   
    pantalla.fill((0, 0, 0))
    pantalla.blit(texto, (100, 50)) 

    pygame.display.update() 

 
pygame.quit() 