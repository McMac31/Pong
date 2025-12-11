import pygame
from ventanaTexto import *

class Paleta:
    def __init__(self,nJugador):
        self.nJugador=nJugador
        self.velocidad=5
        self.puntos=0

        if self.nJugador == 1:
            self.rect=pygame.Rect(30,250,30,80)
        else:
            self.rect=pygame.Rect(940,250,30,80)
    
    #Dibujar la paleta
    def Dibujar(self):
        self.Dibujo_Paleta=pygame.draw.rect(ventana,"white",self.rect)
        
           
    #Captura de movimientos para cada jugador
    def Mover(self):
        teclas= pygame.key.get_pressed()
        if self.rect.y> 520:
                    self.rect.y=520
        if self.rect.y == -5:
            self.rect.y=0
            
    
        if self.nJugador==1:
            if teclas[pygame.K_w]:
                self.rect.y-=self.velocidad
            if teclas[pygame.K_s]:
                self.rect.y+=self.velocidad
        else:
            if teclas[pygame.K_UP]:
                self.rect.y-=self.velocidad
            if teclas[pygame.K_DOWN]:
                self.rect.y+=self.velocidad