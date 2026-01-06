import pygame 
import sys
import random 
liste_ale = [0.5, -0.5, 0.25, -0.25, 0.75, -0.75]
ale=random.choice(liste_ale)
pygame.init()
x_diagonale=0.5
width,heigth=1000,700
vitesse=5
x_joueur1=500
y_joueur1=0
heigth_joueur1=10
width_joueur1=100
joueur1=pygame.Rect(x_joueur1,y_joueur1,width_joueur1,heigth_joueur1)
x_joueur2=500
y_joueur2=690
heigth_joueur2=10
width_joueur2=100
joueur2=pygame.Rect(x_joueur2,y_joueur2,width_joueur2,heigth_joueur2)
heigth_balle=25
width_balle=25
x_balle=450
y_balle=350
vitesse_balle=7
balle=pygame.Rect(x_balle,y_balle,width_balle,heigth_balle)
x_balle1=500
y_balle1=300
vitesse_balle1=5
balle1=pygame.Rect(x_balle1,y_balle1,width_balle,heigth_balle)
x_balle2=550
y_balle2=250
vitesse_balle2=6
balle2=pygame.Rect(x_balle2,y_balle2,width_balle,heigth_balle)
x_balle3=600
y_balle3=200
vitesse_balle3=4
balle3=pygame.Rect(x_balle2,y_balle2,width_balle,heigth_balle)
screen=pygame.display.set_mode((width,heigth))
pygame.display.set_caption("")
clock=pygame.time.Clock()
running=True
debut=pygame.time.get_ticks()
while running:
    clock.tick(60)
    score=(pygame.time.get_ticks() -debut)//1000
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    keys=pygame.key.get_pressed()
    #haut
    if keys[pygame.K_LEFT]:
        x_joueur1-=vitesse
    if keys[pygame.K_RIGHT]:
        x_joueur1+=vitesse
    if keys[pygame.K_q]:
        x_joueur2-=vitesse
    if keys[pygame.K_d]:
        x_joueur2+=vitesse
    y_balle += vitesse_balle
    balle.y = y_balle
    y_balle1+=vitesse_balle1
    balle1.y=y_balle1
    y_balle2+=vitesse_balle2
    balle2.y=y_balle2
    y_balle3+=vitesse_balle3
    balle3.y=y_balle3


    x_balle+=x_diagonale
    balle.x=x_balle

    x_balle1+=x_diagonale
    balle1.x=x_balle1
    x_balle2+=x_diagonale
    balle2.x=x_balle2
    x_balle3+=x_diagonale
    balle3.x=x_balle3
 
    if balle.colliderect(joueur1) :
        ale=random.choice(liste_ale)
        vitesse_balle = 5
        x_diagonale=ale
        balle.top = joueur1.bottom 
    if balle.colliderect(joueur2) :
        ale=random.choice(liste_ale)
        vitesse_balle = -5
        x_diagonale=ale
        balle.bottom = joueur2.top
    if balle1.colliderect(joueur1) :
        ale=random.choice(liste_ale)
        vitesse_balle1 = 5
        x_diagonale=ale
        balle1.top = joueur1.bottom 
    if balle1.colliderect(joueur2) :
        ale=random.choice(liste_ale)
        vitesse_balle1 = -5
        x_diagonale=ale
        balle1.bottom = joueur2.top
    if balle2.colliderect(joueur1) :
        ale=random.choice(liste_ale)
        vitesse_balle2 = 6
        x_diagonale=ale
        balle2.top = joueur1.bottom 
    if balle2.colliderect(joueur2) :
        ale=random.choice(liste_ale)
        vitesse_balle2 = -6
        x_diagonale=ale
        balle2.bottom = joueur2.top 
    if balle3.colliderect(joueur1) :
        ale=random.choice(liste_ale)
        vitesse_balle3 = 5
        x_diagonale=ale
        balle3.top = joueur1.bottom 
    if balle3.colliderect(joueur2) :
        ale=random.choice(liste_ale)
        vitesse_balle3 = -5
        x_diagonale=ale
        balle3.bottom = joueur2.top
    joueur1.x = x_joueur1
    joueur2.x = x_joueur2
    screen.fill((30,30,30))
    pygame.draw.rect(screen,(0,200,0),joueur1)
    pygame.draw.rect(screen,(0,200,0),joueur2)
    pygame.draw.rect(screen,(255,0,0),balle)
    pygame.draw.rect(screen,(255,0,0),balle1)
    pygame.draw.rect(screen,(255,0,0),balle2)
    pygame.draw.rect(screen,(255,0,0),balle3)
    pygame.display.flip()
pygame.quit()
sys.exit() 