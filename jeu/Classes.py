import os
import sys
import math


racine = os.path.dirname(os.path.dirname(__file__))
dossier_structures = os.path.join(racine, "structures")
sys.path.append(dossier_structures)

from pile import Pile
from maillon import Maillon
from files import Files
from liste import List

from random import *
import pygame


DOSSIER_DE_BASE = os.path.dirname(os.path.abspath(__file__))
DOSSIER_CARTE = os.path.join(DOSSIER_DE_BASE, "vue", "assets")


pygame.init()
screen = pygame.display.set_mode((1,1))
#dimension de la carte peut etre utile ailleur pour ça que c'est en global(deja utilisé pour le point jaune au cas ou on decide de changer la taille)
CARTE_H = pygame.image.load(os.path.join(DOSSIER_CARTE, "dos.png")).convert_alpha().get_height()/3
CARTE_W = pygame.image.load(os.path.join(DOSSIER_CARTE, "dos.png")).convert_alpha().get_width()/3
pygame.quit()


# --- --- --- --- Classe Carte --- --- --- ---
class Carte(Maillon):
    def __init__(self, couleur, num):
        self.couleur = couleur
        self.num = num
        self.visible = False
        super().__init__(self)

        # interface
        self.rect = None

    def retourner(self):
        self.visible = True

    def isPairePouilleux(self, carte):
        if self.num != carte.num:
            return False

        noirs = ("pique", "trefle")
        rouges = ("coeur", "carreau")

        return (self.couleur in noirs and carte.couleur in noirs) or \
               (self.couleur in rouges and carte.couleur in rouges)

    def draw(self, screen, x, y):
        if self.visible:
            chemin = os.path.join(DOSSIER_CARTE, f"{self.num}-{self.couleur}.png")
        else:
            chemin = os.path.join(DOSSIER_CARTE, "dos.png")
        
         
        image = pygame.image.load(chemin).convert_alpha()
        image = pygame.transform.scale(image, (CARTE_W, CARTE_H))
        self.rect = image.get_rect(topleft=(x, y))
        screen.blit(image, self.rect)

    def isClicked(self, pos):
        return self.rect is not None and self.rect.collidepoint(pos)
    
    def __str__(self):
        v = "Visible" if self.visible else "Cachée"
        return f"[{self.num} de {self.couleur} ({v})]"

# --- --- --- --- Classe Main --- --- --- ---    
class Main:
    def __init__(self):
        self.jeu = Files()
        self.nbCartes = 0

    def addCarte(self, carte):
        self.jeu.enfiler(carte)
        self.nbCartes += 1

    def suppCarte(self, rang):
        self.nbCartes -= 1
        return self.jeu.supprMaillonRang(rang)

    def shuffle(self):
        melange = Files()
        taille = self.jeu.size() - 1

        for i in range(taille):
            indice = round(random() * (taille - i))
            melange.enfiler(self.jeu.supprMaillonRang(indice))

        melange.enfiler(self.jeu.defiler())
        self.jeu = melange

    def sumBlackJack(self):
        total = 0
        nbAs = 0

        for _ in range(self.nbCartes):
            carte = self.jeu.defiler()

            if carte.num > 10:
                total += 10
            elif carte.num == 1:
                total += 11
                nbAs += 1
            else:
                total += carte.num

            self.jeu.enfiler(carte)

        while total > 21 and nbAs > 0:
            total -= 10
            nbAs -= 1

        return total

    def retirerPaires(self): 
        if self.nbCartes < 2:
            return

        a_garder = Files() 
        nb = 0

        while not self.jeu.isVide():
            c = self.jeu.defiler()
            paire = False

            for i in range(nb):
                c_gard = a_garder.defiler()
                if c_gard.isPairePouilleux(c) and not paire:
                    paire = True   # on supprime la paire
                    nb -= 1
                else:
                    a_garder.enfiler(c_gard)  # on garde tout le reste

                
            if not paire:
                a_garder.enfiler(c)
                nb+=1

        self.jeu = a_garder
        self.nbCartes = self.jeu.size()
        if paire:
            return c
        else:
            return


    def donnerCarteAleatoire(self):
        rang = randint(0, self.nbCartes - 1)
        carte = self.jeu.supprMaillonRang(rang)
        self.nbCartes -= 1
        return carte

    def draw(self, screen, x, y):
        max_par_ligne = 6
        espace = 50

        lignes = math.ceil(self.nbCartes / max_par_ligne)
        largeur_ligne = max_par_ligne * espace

        for i in range(self.nbCartes):
            carte = self.jeu.defiler()

            ligne = i // max_par_ligne
            colonne = i % max_par_ligne

            nb_cette_ligne = min(max_par_ligne, self.nbCartes - ligne * max_par_ligne)
            largeur = nb_cette_ligne * espace
            depart_x = x - largeur // 2

            px = depart_x + colonne * espace
            py = y + ligne * int(CARTE_H - 15)

            carte.draw(screen, px, py)
            self.jeu.enfiler(carte)


    def jeuOuvert(self):
        for _ in range(self.nbCartes):
            carte = self.jeu.defiler()
            carte.visible = True
            self.jeu.enfiler(carte)

    def jeuFermer(self):
        for _ in range(self.nbCartes):
            carte = self.jeu.defiler()
            carte.visible = False
            self.jeu.enfiler(carte)

    def getCartes(self):
        cartes = Files()

        for _ in range(self.nbCartes):
            carte = self.jeu.defiler()
            cartes.enfiler(carte)
            self.jeu.enfiler(carte)

        return cartes
    
    def __str__(self):
        if self.nbCartes == 0:
            return "Main vide"
        
        resultat = f"Main ({self.nbCartes} cartes) : "
        for i in range(self.nbCartes):
            carte = self.jeu.defiler()
            resultat += str(carte) + (" , " if i < self.nbCartes - 1 else "")
            self.jeu.enfiler(carte)
            
        return resultat

# --- --- --- --- Classe Pioche --- --- --- ---
class Pioche:
    #variables : cartes (Pile), defausse (Pile), nbCartes(int)

    def __init__(self, pouilleux = False):
        self.cartes = Pile()
        self.defausse = Pile()
        for couleur in (["coeur", "pique", "carreau", "trefle"]):
            for valeur in range (1,14):
                if pouilleux == True and couleur == "trefle" and valeur == 11:
                    continue
                else:
                    carte = Carte(couleur, valeur)
                    self.cartes.empile(carte)
        self.nbCarte = self.cartes.size()

    def melange(self):
        melange = Pile()
        taille = self.cartes.size() -1
        tailleRestante = taille
        for i in range(0, taille):
            indice = round(random()*tailleRestante)
            melange.empile(self.cartes.supprMaillonRang(indice))
            tailleRestante += -1
        melange.empile(self.cartes.depile())
        self.cartes = melange

    def piocher(self):
        carte = self.cartes.depile()
        self.defausse.empile(carte)
        self.nbCarte += -1
        return carte
    
    def rebrasser(self):
        self.cartes = self.defausse
        self.defausse.videPile()
        self.nbCarte = self.cartes.size()
        self.melange()

    def __str__(self):
        return (str)(self.cartes)


# --- --- --- --- Classe Joueur --- --- --- ---
class Joueur(Maillon):
    nbJ = 0

    def __init__(self):
        self.id = Joueur.nbJ + 1
        self.argent = 100
        self.main = Main()
        self.mise = 10
        self.isPlaying = False
        Joueur.nbJ += 1

        super().__init__(self)

    def sumScore(self):
        return self.main.sumBlackJack()

    def hasBust(self):
        self.isPlaying = False
        return self.sumScore() > 21
    
    def piocherChez(self, autre, retourne=False):
        carte = autre.main.donnerCarteAleatoire()
        if retourne:
            carte.valeur.retourner()
        self.main.addCarte(carte)
    
    def aPlusCarte(self):
        return self.main.jeu.isVide()

    def draw(self, screen, x, y, show_money=False):
        self.main.draw(screen, x, y)
        if show_money:
            font = pygame.font.Font(None, 30)
            if self.id == Joueur.nbJ:
                txt = font.render("Maison | " + str(self.main.sumBlackJack()), True, (255,2,2))
            else:
                txt = font.render("Joueur : " + str(self.id) + " | " + str(self.argent) + " €" + " | " + str(self.main.sumBlackJack()), True, (0,0,0))
            screen.blit(txt, (x-30, y - 25))

# --- --- --- --- Classe BlackJack --- --- --- ---
class BlackJack:

    def __init__(self, nbJoueurs):
        self.nbJoueurs = nbJoueurs
        self.pioche = Pioche()
        self.joueurs = Files()
        for _ in range(nbJoueurs):
            self.joueurs.enfiler(Joueur())

        self.maison = Joueur()
        self.joueurCourant = None
        self.indexCourant = 0
        self.partieFinie = False

        self.demarrerPartie()

    # ----------------- Distribution -----------------

    def distribue(self, joueur, visible=True):
        carte = self.pioche.piocher()
        if visible:
            carte.retourner()
        joueur.main.addCarte(carte)

    def demarrerPartie(self):
        self.pioche = Pioche()
        self.pioche.melange()

        # reset joueurs
        for _ in range(self.nbJoueurs):
            j = self.joueurs.defiler()
            j.main = Main()
            j.mise = 10
            j.argent -= 10
            j.isPlaying = False
            self.joueurs.enfiler(j)

        self.maison.main = Main()

        # 2 cartes joueurs
        for _ in range(2):
            for _ in range(self.nbJoueurs):
                j = self.joueurs.defiler()
                self.distribue(j)
                self.joueurs.enfiler(j)

        # maison : 1 visible + 1 cachée
        self.distribue(self.maison, True)
        self.distribue(self.maison, False)

        self.indexCourant = 0
        self.joueurCourant = self.joueurs.defiler()
        self.joueurCourant.isPlaying = True
        self.joueurs.enfiler(self.joueurCourant)

        self.partieFinie = False

    # ----------------- Actions -----------------

    def hit(self):
        if self.partieFinie:
            return
        self.distribue(self.joueurCourant)
        if self.joueurCourant.hasBust():
            screen = pygame.display.get_surface()  
            font = pygame.font.Font(None, 50)
            txt = font.render("BUST !", True, (255, 255, 255))
            
            rect = pygame.Rect(400, 300, 300, 100)
            pygame.draw.rect(screen, (180, 40, 40), rect, border_radius=8)
            screen.blit(txt, txt.get_rect(center=rect.center))
            pygame.display.flip()

            # Petit délai 
            pygame.time.delay(1000)
            self.stand()

    def stand(self):
        self.joueurCourant.isPlaying = False
        self.passerAuSuivant()

    def doubler(self):
        j = self.joueurCourant
        if j.argent >= j.mise:
            j.argent -= j.mise
            j.mise *= 2
            self.distribue(j)
            self.stand()

    # ----------------- Tours -----------------

    def passerAuSuivant(self):
        self.indexCourant += 1

        if self.indexCourant >= self.nbJoueurs:
            self.jouerMaison()
            self.finDeManche()
            return

        self.joueurCourant = self.joueurs.defiler()
        self.joueurCourant.isPlaying = True
        self.joueurs.enfiler(self.joueurCourant)

    def jouerMaison(self):
        screen = pygame.display.get_surface()  
        font = pygame.font.Font(None, 40)
        
        # retourner la carte cachée
        cartes = self.maison.main.getCartes()
        premiere = True
        for i in range(self.maison.main.nbCartes):
            c = cartes.defiler()
            cartes.enfiler(c)
            if premiere:
                premiere = False
            else:
                c.retourner()

        # Affiche un message avant que la maison commence
        screen.fill((0, 120, 0)) 
        self.draw(screen)          # dessine les cartes actuelles
        txt = font.render("La maison retourne sa carte cachée...", True, (255, 215, 0))
        screen.blit(txt, (50, 50))
        pygame.display.flip()
        pygame.time.delay(1000)  

        while self.maison.sumScore() < 17:
            self.distribue(self.maison)
            
            # Affiche message sur ce que fait la maison
            screen.fill((0, 120, 0))
            self.draw(screen)
            txt2 = font.render("La maison HIT", True, (255, 215, 0))
            screen.blit(txt2, (50, 50))
            pygame.display.flip()
            pygame.time.delay(2000)
        screen.fill((0, 120, 0))
        self.draw(screen)
        txt2 = font.render("La maison STAND", True, (255, 215, 0))
        screen.blit(txt2, (50, 50))
        pygame.display.flip()
        pygame.time.delay(2000)
        


    # ----------------- Résultats -----------------

    def finDeManche(self):
        scoreMaison = self.maison.sumScore()
        recap = []# C'est moi, Yonis l'auteur de ce tableau donc s'il vous plait ne penalisez pas corentin :(

        for _ in range(self.nbJoueurs):
            j = self.joueurs.defiler()
            scoreJoueur = j.sumScore()
            gain = 0

            if scoreJoueur > 21:
                gain = 0
            elif scoreMaison > 21 or scoreJoueur > scoreMaison:
                gain = j.mise * 2
                j.argent += gain
            elif scoreJoueur == scoreMaison:
                gain = j.mise
                j.argent += gain

            recap.append((j.id, scoreJoueur, gain))  # pour le tableau
            j.mise = 10
            self.joueurs.enfiler(j)

        self.partieFinie = True

        # Affichage du tableau récapitulatif 
        screen = pygame.display.get_surface()
        font_title = pygame.font.Font(None, 50)
        font_text = pygame.font.Font(None, 36)

        rect_w, rect_h = 400, 50 + 50 * len(recap)
        rect_x = (screen.get_width() - rect_w) // 2
        rect_y = (screen.get_height() - rect_h) // 2
        pygame.draw.rect(screen, (50, 50, 50), (rect_x, rect_y, rect_w, rect_h), border_radius=10)
        pygame.draw.rect(screen, (255, 255, 255), (rect_x, rect_y, rect_w, rect_h), 2, border_radius=10)

        # Titre
        txt = font_title.render("Récapitulatif", True, (255, 215, 0))
        screen.blit(txt, txt.get_rect(center=(rect_x + rect_w // 2, rect_y + 30)))

        # Infos joueurs
        for i, (jid, score, gain) in enumerate(recap):
            line_txt = f"Joueur {jid} : Score {score} | Gain {gain} €"
            txt_line = font_text.render(line_txt, True, (255, 255, 255))
            screen.blit(txt_line, (rect_x + 20, rect_y + 60 + i * 40))

        pygame.display.flip()
        pygame.time.delay(2000) 


    # ----------------- Dessin -----------------

    def draw(self, screen):
        w, h = screen.get_size()
        cx = w // 2
        cy = int(h * 0.16)   #plus c'est petit plus on remonte l'arc
        r = int(w * 0.2) #plus c'est petit plus les joueurs sont proches

        # Maison
        self.maison.draw(screen, cx-100, 50, True)

        # Joueurs en arc
        r = 350
        start = 0
        end = math.pi
        step = (end-start)/(self.nbJoueurs-1)

        for i in range(self.nbJoueurs):
            j = self.joueurs.defiler()
            angle = start + i*step
            x = cx + int(math.cos(angle)*r)
            y = cy + int(math.sin(angle)*r)

            j.draw(screen, x, y, True)

            if j == self.joueurCourant:
                pygame.draw.circle(screen, (255,200,0), (x+35, y+CARTE_H + 10), 8)

            self.joueurs.enfiler(j)








    



class Bouton:
    def __init__(self, texte, x, y, w, h, couleur, action):
        self.rect = pygame.Rect(x, y, w, h)
        self.texte = texte
        self.couleur = couleur
        self.action = action

    def draw(self, screen):
        pygame.draw.rect(screen, self.couleur, self.rect, border_radius=8)
        pygame.draw.rect(screen, (255,255,255), self.rect, 2, border_radius=8)
        font = pygame.font.Font(None, 32)
        txt = font.render(self.texte, True, (255,255,255))
        screen.blit(txt, txt.get_rect(center=self.rect.center))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)



class Pouilleux:
    def __init__(self):
        self.joueurs = List() # Ta List() de 4 objets Joueur
        for i in range(4):
            j = Joueur()
            j.id = i
            self.joueurs.ajoutMaillonQueue(j)
        self.message = "À vous de jouer ! Piochez à gauche ou à droite."
        self.terminé = False
        self.pioche = Pioche(True)
        self.defausse = Pile()
        self.nbJoueur = 4
        self.classement = List()
        self.demarrerPartie()
        self.actuel = 0

    def gauche(self, i):
        for _ in range(3):  # max 3 voisins
            i = (i - 1) % 4
            if not self.joueurs.getMaillonRang(i).valeur.aPlusCarte():
                return i
        return i

    def droite(self, i):
        for _ in range(3):
            i = (i + 1) % 4
            if not self.joueurs.getMaillonRang(i).valeur.aPlusCarte():
                return i
        return i

    def demarrerPartie(self):
        self.distribuer()
        for i in range(4):
            c = self.joueurs.getMaillonRang(i).main.retirerPaires()
            if c:
                self.defausse.empile(Maillon(c))
                

    def distribuer(self):
        i = 0
        while self.pioche.nbCarte > 3 :
            self.joueurs.getMaillonRang(i).main.addCarte(self.pioche.piocher())
            self.joueurs.getMaillonRang(i).main.addCarte(self.pioche.piocher())
            self.joueurs.getMaillonRang(i).main.addCarte(self.pioche.piocher())
            i = (i+1)%4
        while not self.pioche.cartes.isVide():
            self.joueurs.getMaillonRang(i).main.addCarte(self.pioche.piocher())
            i = (i+1)%4


    def get_joueur(self, idx):
        m = self.joueurs.tete
        while m:
            if m.valeur.id == idx: return m.valeur
            m = m.suivant
        return None

    def tour(self, choix=None):
        screen = pygame.display.get_surface()  # récupère l'écran actuel
        font = pygame.font.Font(None, 36)

        j = self.joueurs.getMaillonRang(self.actuel).valeur

        if j.aPlusCarte():
            self.actuel = (self.actuel + 1) % 4
            if self.actuel == 0:
                self.message = "À vous de jouer ! Piochez à gauche ou à droite."
            else:
                self.message = f"L'IA {self.actuel} réfléchit..."
            
            return
            

        if not j.aPlusCarte():
            # Choix du joueur humain
            if self.actuel == 0:
                if choix == "gauche":
                    idx = self.gauche(self.actuel)
                    self.message = "Vous piochez à gauche..."
                else:
                    idx = self.droite(self.actuel)
                    self.message = "Vous piochez à droite..."
                retourne = True
            else:
                # IA pioche
                if random() < 0.5:
                    idx = self.gauche(self.actuel)
                    self.message = f"L'IA {self.actuel} pioche à gauche"
                else:
                    idx = self.droite(self.actuel)
                    self.message = f"L'IA {self.actuel} pioche à droite"
                retourne = False

            cible = self.joueurs.getMaillonRang(idx).valeur
            j.piocherChez(cible, retourne)
            if cible.main.jeu.isVide():
                self.classement.ajoutMaillonQueue(Maillon(cible))
            c = j.main.retirerPaires()
            if c:
                self.defausse.empile(Maillon(c))
            if j.aPlusCarte():
                self.classement.ajoutMaillonQueue(Maillon(j))

            # Redessiner le jeu avec message
            screen.fill((0, 150, 0))
            self.draw(screen)  # dessine toutes les mains et le message
            pygame.display.flip()
            pygame.time.delay(1000)  # délai pour que le joueur voie la pioche 

        # Passage au joueur suivant
        self.actuel = (self.actuel + 1) % 4
        if self.actuel == 0:
            self.message = "À vous de jouer ! Piochez à gauche ou à droite."
        else:
            self.message = f"L'IA {self.actuel} réfléchit..."

    

    def estFini(self):
        joueurInGame = 0
        for i in range (4):
            j = self.joueurs.getMaillonRang(i).valeur
            if not j.aPlusCarte() :
                joueurInGame += 1

        return joueurInGame == 1


    def draw(self, screen):
        largeur, hauteur = screen.get_size()

        # Dessine tous les joueurs
        for i in range(4):
            joueur = self.joueurs.getMaillonRang(i)
            if( i == 0): # bas
                x,y = largeur//2, hauteur - 250
            elif i == 1:# gauche
                x,y = 200, hauteur - 500
            elif i == 2:# haut
                x,y = largeur//2, 25
            else:# droite
                x,y = largeur - 200, hauteur - 500
            joueur.draw(screen, x, y, show_money=False)

            if i == self.actuel:
                pygame.draw.circle(screen, (255,200,0), (x+35, y+CARTE_H + 10), 8)

            if(i == 0):
                joueur.main.jeuOuvert()
            else:
                joueur.main.jeuFermer()

        paire = self.defausse.depile()
        if paire is not None:
            paire.valeur.retourner()
            paire.valeur.draw(screen, 500, 280)
            paire.valeur.draw(screen, 550, 280)
            self.defausse.empile(paire)

        # Affiche message du jeu
        font = pygame.font.Font(None, 36)
        txt = font.render(self.message, True, (255, 215, 0))  # couleur jaune doré si jamais
        screen.blit(txt, (10, 10))

    def finDePartie(self):
        
        actuel = self.joueurs.tete
        while actuel is not None:
            if not actuel.valeur.aPlusCarte():
                self.classement.ajoutMaillonQueue(Maillon(actuel.valeur))
            actuel = actuel.suivant
    
        # Affichage du tableau récapitulatif 
        screen = pygame.display.get_surface()
        font_title = pygame.font.Font(None, 50)
        font_text = pygame.font.Font(None, 36)

        rect_w, rect_h = 400, 50 + 50 * self.classement.size()
        rect_x = (screen.get_width() - rect_w) // 2
        rect_y = (screen.get_height() - rect_h) // 2
        pygame.draw.rect(screen, (50, 50, 50), (rect_x, rect_y, rect_w, rect_h), border_radius=10)
        pygame.draw.rect(screen, (255, 255, 255), (rect_x, rect_y, rect_w, rect_h), 2, border_radius=10)

        # Titre
        txt = font_title.render("Récapitulatif", True, (255, 215, 0))
        screen.blit(txt, txt.get_rect(center=(rect_x + rect_w // 2, rect_y + 30)))

        # Infos joueurs
        actuel = self.classement.tete
        i = 0
        qui = ""
        status = ""
        while actuel is not None:
            if actuel.valeur.id == 0:
                qui = "Joueur"
            else:
                qui = f"IA {actuel.valeur.id}"
            if i < 3:
                status = "Gagant"
            else:
                status = "Perdant"
            line_txt = status + " : " + qui
            txt_line = txt_line = font_text.render(line_txt, True, (255, 255, 255))
            screen.blit(txt_line, (rect_x + 20, rect_y + 60 + i * 40))
            actuel = actuel.suivant
            i+=1

        pygame.display.flip()
        pygame.time.delay(4000) 















