import pygame
import random
class Enemy:
    #Constructor
    def __init__(self, ancho, alto, imagen):
        self.size = 40
        self.ancho = ancho
        self.alto = alto
        self.imagen = imagen
        self.reset_pos()
    
    # GETTERS
    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def get_size(self):
        return self.size

    # SETTERS
    def set_x(self, x):
        self.x = x

    def set_y(self, y):
        self.y = y
        
    #Pone el enemigo en un lugar aleatorio arriba y le da velocidad
    def reset_pos(self):
        self.x = random.randint(0, self.ancho - self.size)
        self.y = random.randint(-200, -50)
        self.speed = random.uniform(2, 5)

    #Hace que el enemigo caiga y cuando llega abajo lo vuelve a subir
    def move(self):
        self.y += self.speed
        if self.y > self.alto:
            self.reset_pos()
            
    #Lo dibuja en pantalla
    def draw(self, surface):
        surface.blit(self.imagen, (self.x, self.y))