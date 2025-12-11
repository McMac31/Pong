import pygame
from pygame.locals import *
from objPelota import Pelota
from ventanaTexto import *
from objPaleta import Paleta

def main():
    #Inicializacion
    Start= True
    #Clase paleta para cada una paleta
    jugador1=Paleta(1)
    jugador2=Paleta(2)
    pelota=Pelota()
    #Bucle principal de juego
    while Start is True:
        ventana.fill((62,119,79))
        fps.tick(60) #Establecemos fps a 60
        jugador1.Dibujar()
        jugador2.Dibujar()
        jugador1.Mover()
        jugador2.Mover()
        pelota.Dibujar()
        pelota.Movimiento()
        ventana.blit(texto_superficiej2,texto_rectj2)
        ventana.blit(texto_superficiej1,texto_rectj1)

        #Colisiones
        if jugador1.Dibujo_Paleta.colliderect(pelota.Dibujo_Pelota):
            #Solo rebotar si la pelota está yendo hacia la IZQUIERDA (< 0)
            if pelota.velocidad_x<0: 
                pelota.velocidad_x*=-1
                golpePelota.play(0)
        #Colisiones
        if jugador2.Dibujo_Paleta.colliderect(pelota.Dibujo_Pelota):
            #Solo rebotar si la pelota está yendo hacia la DERECHA (> 0)
            if pelota.velocidad_x>0:
                pelota.velocidad_x*=-1
                golpePelota.play(0)
        #Verificamos que se ha puntuado y reiniciamos la pelota
        if pelota.pelotaX==0:
                pelota.pelotaX=500
                pelota.pelotaY=300
                jugador2.puntos+=1
                sonidoPuntuado.play(0)
        if pelota.pelotaX==1000:
                pelota.pelotaX=500
                pelota.pelotaY=300
                jugador1.puntos+=1
                sonidoPuntuado.play(0)
        #Mostrar puntaje en tiempo real en pantalla para el J1
        txtPuntaje_J1=fuente.render(f'{jugador1.puntos}',suavizado,color)
        rectPuntaje_J1=txtPuntaje_J1.get_rect()
        rectPuntaje_J1.center=(200,80)
        ventana.blit(txtPuntaje_J1,rectPuntaje_J1)

        #Mostrar puntaje en tiempo real en pantalla para el J2
        txtPuntaje_J2=fuente.render(f'{jugador2.puntos}',suavizado,color)
        rectPuntaje_J2=txtPuntaje_J2.get_rect()
        rectPuntaje_J2.center=(800,80)
        ventana.blit(txtPuntaje_J2,rectPuntaje_J2)
        #Actualizar ventan
        pygame.display.flip()
        #Metodo para salir si se le da a la X de la ventana
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                quit()
    
if __name__=='__main__':
     main()

    
    
   