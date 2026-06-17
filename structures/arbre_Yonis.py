class MaillonArbre:
    def __init__(self, valeur):
        self.valeur = valeur
        self.filsG = None
        self.filsD = None

    def equals(self, valeur):
        if (valeur == self.valeur):
            return True
        else :
            return False
        
    def reset(self):
        self.filsD = None
        self.filsG = None
        return self
    
class ABR:
    def __init__(self):
        self.racine = None

    def isVide(self):
        return self.racine is None

    def videArbre(self):
        self.racine = None

    def hauteur(self, maillon):
        if maillon is None:
            return 0
        return 1 + max(self.hauteur(maillon.filsG), self.hauteur(maillon.filsD))

    def recherche(self, maillon, valeur):
        if maillon is None:
            return None
        if maillon.valeur == valeur:
            return maillon
        elif valeur < maillon.valeur:
            return self.recherche(maillon.filsG, valeur)
        else:
            return self.recherche(maillon.filsD, valeur)

    def hauteur(self, maillon : MaillonArbre):
        max = 0
        if (maillon.filsD is not None):
            hD = self.hauteur(maillon.filsD)
            if(max < hD):
                max = hD
        if (maillon.filsG is not None):
            hG = self.hauteur(maillon.filsG)
            if(max < hG):
                max = hG
        return max + 1
    
    def min(self, maillon):
        if maillon is None:
            return None
        while maillon.filsG is not None:
            maillon = maillon.filsG
        return maillon
    
    def max(self, maillon):
        if maillon is None:
            return None
        while maillon.filsD is not None:
            maillon = maillon.filsD
        return maillon
    
    def ajoutValeur(self, valeur):
        if self.racine is None:
            self.racine = MaillonArbre(valeur)
        else:
            courant = self.racine
            while True:
                if valeur < courant.valeur:
                    if courant.filsG is None:
                        courant.filsG = MaillonArbre(valeur)
                        return
                    courant = courant.filsG
                else:
                    if courant.filsD is None:
                        courant.filsD = MaillonArbre(valeur)
                        return
                    courant = courant.filsD
    
    def ajoutValeur(self, valeur):
        if (self.racine is None):
            self.racine = MaillonArbre(valeur)
        else :
            parentAjout = self.racine
            flag = True
            while (flag):
                if (parentAjout.valeur >= valeur):
                    if (parentAjout.filsG is None):
                        flag = False
                    else:
                        parentAjout = parentAjout.filsG
                else:
                    if (parentAjout.filsD is None):
                        flag = False
                    else:
                        parentAjout = parentAjout.filsD
            self.ajoutA(parentAjout, valeur)
    
    def supprValeur(self, valeur):
        self.racine = self._supprRec(self.racine, valeur)

    def _supprRec(self, maillon, valeur):
        if maillon is None:
            return None

        if valeur < maillon.valeur:
            maillon.filsG = self._supprRec(maillon.filsG, valeur)
        elif valeur > maillon.valeur:
            maillon.filsD = self._supprRec(maillon.filsD, valeur)
        else:
            if maillon.filsG is None and maillon.filsD is None:
                return None
            if maillon.filsG is None:
                return maillon.filsD
            if maillon.filsD is None:
                return maillon.filsG
            successeur = self.min(maillon.filsD)
            maillon.valeur = successeur.valeur
            maillon.filsD = self._supprRec(maillon.filsD, successeur.valeur)

        return maillon

    def parcoursInfixe(self, maillon):
        if maillon:
            self.parcoursInfixe(maillon.filsG)
            self.parcoursInfixe(maillon.filsD)

    def getParent(self, courant, enfant):
        if courant is None or courant == enfant:
            return None
        if courant.filsG == enfant or courant.filsD == enfant:
            return courant
        if enfant.valeur < courant.valeur:
            return self.getParent(courant.filsG, enfant)
        else:
            return self.getParent(courant.filsD, enfant)