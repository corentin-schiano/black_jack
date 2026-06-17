import pygame
from Classes import *
from files import *

pygame.init()
screen = pygame.display.set_mode((1100, 700))
pygame.display.set_caption("BlackJack")
clock = pygame.time.Clock()
global jeu

def initMenu():
    global jeu
    jeu = None
    buttons.videFile()

    btn_BJ    = Bouton("BlackJack", 400, 300, 120, 50, NOIR, initChoix)
    btn_Pouilleux  = Bouton("Pouilleux", 580, 300, 120, 50, ROUGE, initPouilleux)
    buttons.enfiler(Maillon(btn_BJ))
    buttons.enfiler(Maillon(btn_Pouilleux))

def initChoix():
    global jeu
    jeu = 1
    buttons.videFile()

    btn2   = Bouton("2", 400, 300, 50, 50, ROUGE, lambda: initBJ(2))
    btn3   = Bouton("3", 460, 300, 50, 50, NOIR, lambda: initBJ(3))
    btn4   = Bouton("4", 520, 300, 50, 50, ROUGE, lambda: initBJ(4))
    btn5   = Bouton("5", 580, 300, 50, 50, NOIR, lambda: initBJ(5))
    buttons.enfiler(Maillon(btn2))
    buttons.enfiler(Maillon(btn3))
    buttons.enfiler(Maillon(btn4))
    buttons.enfiler(Maillon(btn5))

def initBJ(nbJoueurs):
    global jeu
    jeu = BlackJack(nbJoueurs)
    buttons.videFile()

    btn_hit    = Bouton("HIT", 100, 580, 120, 50, NOIR, jeu.hit)
    btn_stand  = Bouton("STAND", 260, 580, 120, 50, ROUGE, jeu.stand)
    btn_double = Bouton("DOUBLE", 420, 580, 120, 50, NOIR, jeu.doubler)
    btn_new    = Bouton("NOUVELLE", 600, 580, 180, 50, ROUGE, jeu.demarrerPartie)
    btn_menu   = Bouton("MENU", 960, 10, 120, 50, NOIR, initMenu)
    buttons.enfiler(Maillon(btn_hit))
    buttons.enfiler(Maillon(btn_stand))
    buttons.enfiler(Maillon(btn_double))
    buttons.enfiler(Maillon(btn_new))
    buttons.enfiler(Maillon(btn_menu))

def initPouilleux():

    global jeu
    jeu = Pouilleux()
    buttons.videFile()

    # Boutons Pouilleux
    btn_G = Bouton("Piocher Droite", 700, 580, 170, 50, NOIR, lambda: jeu.tour(choix="gauche"))
    btn_D = Bouton("Piocher Gauche", 300, 580, 170, 50, ROUGE, lambda: jeu.tour(choix="droite"))
    btn_R = Bouton("SHUFFLE", 900, 580, 120, 50, ROUGE, lambda: jeu.joueurs.getMaillonRang(0).main.shuffle())
    btn_menu   = Bouton("MENU", 960, 10, 120, 50, NOIR, initMenu)
    buttons.enfiler(Maillon(btn_G))
    buttons.enfiler(Maillon(btn_D))
    buttons.enfiler(Maillon(btn_R))
    buttons.enfiler(Maillon(btn_menu))


NOIR = (30,30,30)
ROUGE = (180,40,40)
jeu = None
buttons = Files()
font = pygame.font.Font(None, 30)

initMenu()

running = True
while running:

    screen.fill((0, 120, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and isinstance(jeu, Pouilleux):
            if jeu.actuel == 0:  # seulement si c'est le joueur humain
                pos = event.pos
                btn = buttons.debut
                while btn:
                    if btn.valeur.clicked(pos):
                        btn.valeur.action()
                        break
                    btn = btn.suivant

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()


            btn = buttons.debut
            while btn is not None:
                if btn.valeur.clicked(pos):
                    btn.valeur.action()
                    break
                btn = btn.suivant
        
        

    # IA automatique
    if isinstance(jeu, Pouilleux) and jeu.actuel != 0 and not jeu.estFini():
        jeu.tour()
        pygame.time.delay(600)

    if isinstance(jeu, Pouilleux) and jeu.actuel == 0:
        if jeu.joueurs.getMaillonRang(0).main.nbCartes == 0:
            jeu.tour(choix="gauche")  
            pygame.time.delay(400)

    if isinstance(jeu, Pouilleux) and jeu.estFini():
        jeu.finDePartie()
        initMenu()

    if (jeu is not None):
        if jeu != 1:
            jeu.draw(screen)

        else:
            txt = font.render("Combien de joueurs ?", True, (255, 255, 255))
            screen.blit(txt, (400, 200))

    else:
        txt = font.render("Choisissez votre mode de jeu :", True, (255, 255, 255))
        screen.blit(txt, (400, 200))


    btn = buttons.debut
    while btn is not None:
        btn.valeur.draw(screen)
        btn = btn.suivant

    pygame.display.flip()
    clock.tick(60)

pygame.quit()