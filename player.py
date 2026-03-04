import pygame
class Player:
    #Constructor
    def __init__(self, x, y, velocidad, imagen, ancho, alto):
        self.x = x
        self.y = y
        self.velocidad = velocidad
        self.imagen = imagen
        self.ancho = ancho
        self.alto = alto
        self.size = 70
        self.__vida = 100  # Aquí ponemos la vida privada. Este sería el atributo de tipo privado.
    
    # GETTERS
    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def get_velocidad(self):
        return self.velocidad

    # SETTERS
    def set_x(self, x):
        self.x = x

    def set_y(self, y):
        self.y = y

    def set_velocidad(self, velocidad):
        self.velocidad = velocidad

    #Función para que la nave se mueva según las teclas que pulsemos
    def move(self, teclas):
        if teclas[pygame.K_LEFT] and self.x > 0:
            self.x -= self.velocidad
        if teclas[pygame.K_RIGHT] and self.x < self.ancho - self.size:
            self.x += self.velocidad
        if teclas[pygame.K_UP] and self.y > 0:
            self.y -= self.velocidad
        if teclas[pygame.K_DOWN] and self.y < self.alto - self.size:
            self.y += self.velocidad

    #Dibuja la nave en la pantalla
    def draw(self, surface):
        surface.blit(self.imagen, (self.x, self.y))
        # Dibujamos con esto la barra de vida
        pygame.draw.rect(surface, (255,0,0), (self.x, self.y-10, self.size, 5))  # El fondo será rojo
        pygame.draw.rect(surface, (0,255,0), (self.x, self.y-10, self.size * self.__vida/100, 5))  # Verde según la vida


    #Crea un rectángulo invisible para poder detectar impactos con los enemigos
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    #Esta nueva función hace que se reste vida al jugador cuando recibe un impacto
    def recibir_impacto(self, daño):
        self.__vida -= daño
        if self.__vida < 0:
            self.__vida = 0

