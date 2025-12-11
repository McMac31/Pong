import pygame
from ventanaTexto import *

#Clase pelota
class Pelota:
    def __init__(self):
        self.velocidad_x=5
        self.velocidad_y=5
        self.reinicio=False
        self.pelotaX=500
        self.pelotaY=300
        
    #Metodo para dibujar la pelota
    def Dibujar(self):
        self.Dibujo_Pelota=pygame.draw.circle(ventana,"white", (self.pelotaX,self.pelotaY), 15 , 0)

    #Movimiento de inicio para la pelota y rebote contra las paredes
    def Movimiento(self):
        self.pelotaX+=self.velocidad_x
        self.pelotaY-=self.velocidad_y
        if self.pelotaY==600:
            self.velocidad_y*=-1
        if self.pelotaY==-5:
            self.velocidad_y*=-1