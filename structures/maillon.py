class Maillon :
        
        def __init__(self, valeur):
                self.valeur = valeur
                self.suivant = None
                self.precedent = None
        
        def equals(self, valeur):
                if (valeur == self.valeur):
                    return True
                else :
                    return False

        def reset(self):
                self.suivant = None
                self.precedent = None
                return self