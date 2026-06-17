from maillon import *

class Pile :
    def __init__(self):
        self.sommet = None
        self.taille = 0

    def isVide(self):
        if (self.sommet is None):
            return True
        else :
            return False
    
    def isPlein(self):
        return (self.taille==0)
        
    def videPile(self):
        self.sommet = None
        self.taille = 0

    def size(self):
        nbMaillon = 0
        actuel = self.sommet
        while (actuel is not None):
            nbMaillon+=1
            actuel = actuel.suivant
        return nbMaillon
    
    def inversePile(self):
        if self.isVide():
            return None
    
        inversePile = Pile()
    
        while not self.isVide():
            maillon = self.depile()
            inversePile.empile(maillon)

        self.sommet = inversePile.sommet
        self.taille = inversePile.taille

        return self

    def empile(self, maillon : Maillon):
        maillon.suivant = self.sommet
        self.sommet = maillon
        self.taille+=1
        return True
    
    def depile(self):
        if (self.isVide()):
            return None
        else :
            maillon = self.sommet
            self.sommet = self.sommet.suivant
            self.taille-=1
            return maillon.reset()


    def ajoutMaillonFin(self, maillon: Maillon):
        if self.isPlein():
            return False

        tmpPile = Pile()  
        while not self.isVide():
            tmpPile.empile(self.depile())

        self.empile(maillon)
        while not tmpPile.isVide():
            self.empile(tmpPile.depile())

        return True
    
    def ajoutMaillonRang(self, maillon: Maillon, rang):
        if self.isPlein():  
            return False

        if rang < 0 or rang > self.size():
            return False

        tmpPile = Pile() 
        for _ in range(rang):
            tmpPile.empile(self.depile())

        self.empile(maillon)
        while not tmpPile.isVide():
            self.empile(tmpPile.depile())
        self.inversePile()

        return True
    


    def suppMaillonFin(self):
        if self.isVide():
            return False

        tmpPile = Pile()
        while self.sommet.suivant is not None:
            tmpPile.empile(self.depile())

        sortant = self.depile()
        while not tmpPile.isVide():
            self.empile(tmpPile.depile())

        return sortant

    
    def supprMaillonRang(self, rang):
        if self.isVide():
            return False
        if rang < 0 or rang >= self.size():
            return False

        tmpPile = Pile()
        for _ in range(rang):
            tmpPile.empile(self.depile())

        maillon = self.depile()

        while not tmpPile.isVide():
            self.empile(tmpPile.depile())

        self.inversePile()

        return maillon

        
    def supprValeurPremier(self, valeur):
        if self.isVide():
            return False

        sortant = None
        tmpPile = Pile()
        while self.sommet is not None and not self.sommet.equals(valeur):
            tmpPile.empile(self.depile())

        if self.sommet is not None:
            sortant = self.depile()

        while not tmpPile.isVide():
            self.empile(tmpPile.depile())
        self.inversePile()

        return sortant

        
    def suppValeurDernier(self, valeur):
        if self.isVide():
            return False

        self.inversePile()
        res = self.supprValeurPremier(valeur)
        self.inversePile()

        return res
    
    def suppValeurTout(self, valeur):
        if self.isVide():
            return False

        sortants = []
        tmpPile = Pile()
        while not self.isVide():
            maillon = self.depile()
            if maillon.equals(valeur):
                sortants.append(maillon)
            else:
                tmpPile.empile(maillon)

        while not tmpPile.isVide():
            self.empile(tmpPile.depile())
        self.inversePile()

        return sortants
        


    def rechercheMaillon(self, maillon: Maillon):
        if self.isVide():
            return -1

        rang = 0
        actuel = self.sommet

        while actuel is not None:
            if actuel is maillon:
                return rang
            actuel = actuel.suivant
            rang += 1

        return -1
    
    def rechercheValeurPremier(self, valeur):
        if self.isVide():
            return -1

        rang = 0
        actuel = self.sommet

        while actuel is not None:
            if actuel.equals(valeur):
                return rang
            actuel = actuel.suivant
            rang += 1

        return -1  

    
    def rechercheValeurDernier(self, valeur):
        if self.isVide():
            return -1

        rang = 0
        rangDernier = -1
        actuel = self.sommet

        while actuel is not None:
            if actuel.equals(valeur):
                rangDernier = rang
            actuel = actuel.suivant
            rang += 1

        return rangDernier
    
    def rechercheValeurTous(self, valeur):
        if self.isVide():
            return []

        rangs = []
        rang = 0
        actuel = self.sommet

        while actuel is not None:
            if actuel.equals(valeur):
                rangs.append(rang)
            actuel = actuel.suivant
            rang += 1

        return rangs
    
    def triPileCroissant(self): #ordre croissant : du bas => le sommet (exemple : [5,4,3,2,0]
        if self.isVide():
            return
        
        sommet = self.depile()
        self.triPileCroissant()
        self.insertPileCroissant(sommet)

    def insertPileCroissant(self, maillon : Maillon):
        if self.isVide() or maillon.valeur >= self.sommet.valeur:
            self.empile(maillon)
            return
        sommet = self.depile()
        self.insertPileCroissant(maillon)
        self.empile(sommet)
    

    def triPileDecroissant(self): #ordre decroissant : du sommet => le bas (exemple : [1,2,6,7,9]
        if self.isVide():
            return
        
        sommet = self.depile()
        self.triPileDecroissant()
        self.insertPileDecroissant(sommet)

    def insertPileDecroissant(self, maillon : Maillon):
        if self.isVide() or maillon.valeur <= self.sommet.valeur:
            self.empile(maillon)
            return
        sommet = self.depile()
        self.insertPileDecroissant(maillon)
        self.empile(sommet)


    def __str__(self):
        affichage = "(Sommet) [" + str(self.sommet.valeur) 
        temp = self.sommet
        while(temp.suivant is not None):
            temp = temp.suivant
            affichage += "] ->  [" + str(temp.valeur)

        affichage += "](Bas)"
        return affichage
            
