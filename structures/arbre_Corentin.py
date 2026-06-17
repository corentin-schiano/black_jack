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
        return (self.racine == None)
    
    def videArbre(self):
        self.racine = None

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
    
    def recherche(self, valeur):
        if self.racine is None:
            return False
        else:
            if self.racine.valeur == valeur:
                return self.racine
            else:
                if self.racine.valeur >= valeur:
                    self.racine.filsG.recherche(valeur)
                else:
                    self.racine.filsD.recherche(valeur)

    def max(self):
        if self.racine is None:
            return False
        else:
            actuel = self.racine
            while actuel.filsD is not None:
                actuel = actuel.filsD
            return actuel
    
    def max(self):
        if self.racine is None:
            return False
        else:
            actuel = self.racine
            while actuel.filsG is not None:
                actuel = actuel.filsG
            return actuel

    def getParent(self, enfant : MaillonArbre):
        if self.racine == enfant:
            return False
        else:
            actuel = self.racine
            while actuel is not None:
                if actuel.filsD == enfant or self.racine.filsG == enfant:
                    return actuel
                elif self.racine.valeur >= enfant.valeur:
                    actuel = actuel.filsG
                else:
                    actuel = actuel.filsD
    
    def ajoutA(self, maillon : MaillonArbre, valeur):
        maillonAjout = MaillonArbre(valeur)
        if (maillon.valeur < valeur):
            maillon.filsD = maillonAjout
        else:
            maillon.filsG = maillonAjout
    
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
    
    def supprValeur(self, maillon : MaillonArbre, valeur):
        if (maillon is None):
            return False
        elif (not self.recherche(valeur)):
            return False
        else:
            noeudSuppr = self.recherche(maillon, valeur)
            retour = MaillonArbre(noeudSuppr.valeur)
            if (noeudSuppr.filsG is None and noeudSuppr.filsD is None):
                parent = self.getParent(noeudSuppr)
                if (parent.valeur > noeudSuppr.valeur):
                    parent.filsG = None
                else:
                    parent.filsD = None
            else:
                candidatG = max(noeudSuppr.filsG)
                candidatD = min(noeudSuppr.filsD)
                if candidatD.filsD is not None and candidatD.filsG is not None:
                    self.supprValeur(noeudSuppr, candidatD)
                    noeudSuppr.valeur = candidatD.valeur
                elif candidatG.filsD is not None and candidatG.filsG is not None:
                    self.supprValeur(noeudSuppr, candidatG)
                    noeudSuppr.valeur = candidatG.valeur
                else:
                    self.supprValeur(noeudSuppr, candidatD)
                    noeudSuppr.valeur = candidatD.valeur
            return retour