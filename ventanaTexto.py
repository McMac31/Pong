import pygame

pygame.init()
pygame.mixer.init()

golpePelota= pygame.mixer.Sound("fxSonido\\tennis-ball-hit.mp3")
golpePelota.set_volume(500)

sonidoPuntuado=pygame.mixer.Sound("fxSonido\\doom-shotgun.mp3")
sonidoPuntuado.set_volume(500)


ventana= pygame.display.set_mode((1000,600))
pygame.display.set_caption("Juego de Pong")
fps=pygame.time.Clock()
fuente=pygame.font.Font("Fuentes\\PressStart2P-Regular.ttf",23)
suavizado=False
color=(255,255,255)

texto_superficiej1=fuente.render('Puntos J1',suavizado,color)
texto_rectj1=texto_superficiej1.get_rect()
texto_rectj1.center=(200,50)

texto_superficiej2=fuente.render('Puntos J2',suavizado,color)
texto_rectj2=texto_superficiej2.get_rect()
texto_rectj2.center=(800,50)