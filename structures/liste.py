from maillon import *

class List :
    def __init__(self):
        self.tete = None
        self.queue = None

    def isVide(self):
        if (self.tete is None):
            return True
        else :
            return False
        
    def videList(self):
        actuel = self.tete
        while (actuel.suivant is not None):
            tmp = actuel.suivant
            actuel.reset()
            actuel = tmp
        self.tete = None
        self.queue = None

    def size(self):
        nbMaillon = 0
        actuel = self.tete
        while (actuel is not None):
            nbMaillon+=1
            actuel = actuel.suivant
        return nbMaillon
    
    def inverseList(self):
        if (self.isVide()):
            return False
        actuel = self.tete
        while (actuel is not None):
            actuel.suivant, actuel.precedent = actuel.precedent, actuel.suivant
            actuel = actuel.precedent
        tmp = self.tete
        self.tete = self.queue
        self.queue = tmp
        return True

    

    def ajoutMaillonTete(self, maillon : Maillon):
        if (self.isVide()):
            self.tete = maillon
            self.queue = maillon
        else :
            maillon.suivant = self.tete
            self.tete.precedent = maillon
            self.tete = maillon
        return self.tete

    def ajoutMaillonQueue(self, maillon : Maillon):
        if (self.isVide()):
            self.tete = maillon
            self.queue = maillon
        else :
            maillon.precedent = self.queue
            self.queue.suivant = maillon
            self.queue = maillon
        return self.tete
    
    def getMaillonRang(self, rang):
        if self.isVide():
            raise IndexError("Liste vide")

        if rang < 0 or rang >= self.size():
            raise IndexError("Rang hors limites")

        actuel = self.tete
        for i in range(rang):
            actuel = actuel.suivant
            
        return actuel
    
    def ajoutMaillonRang(self, maillon : Maillon, rang):
        if (rang<0 or rang>self.size()):
            return False
        if (rang == 0):
            self.ajoutMaillonTete(maillon)
            return True
        if (rang == self.size()):
            self.ajoutMaillonQueue(maillon)
            return True
        actuel = self.tete
        for i in range(0, rang):
            actuel = actuel.suivant
        maillon.precedent = actuel.precedent
        actuel.precedent.suivant = maillon
        maillon.suivant = actuel
        actuel.precedent = maillon
        return True



    def supprMaillonTete(self):
        if (self.isVide()):
            return False
        if self.tete == self.queue:
            self.tete.reset()
            self.tete = None
            self.queue = None
        else:
            suppr = self.tete
            self.tete = self.tete.suivant
            self.tete.precedent = None
            suppr.reset()
        return suppr


    def supprMaillonQueue(self):
        if (self.isVide()):
            return False
        if self.tete == self.queue:
            self.tete.reset()
            self.tete = None
            self.queue = None
        else:
            suppr = self.queue
            self.queue = self.queue.precedent
            self.queue.suivant = None
            suppr.reset()
        return self.tete

    
    def supprMaillonRang(self, rang):
        if (rang<0 or rang>=self.size()):
            return False
        if (rang == 0):
            self.supprMaillonTete()
            return True
        if (rang == self.size()-1):
            self.supprMaillonQueue()
            return True
        actuel = self.tete
        for i in range(0, rang):
            actuel = actuel.suivant
        suppr = actuel
        actuel.precedent.suivant = actuel.suivant
        actuel.suivant.precedent = actuel.precedent
        suppr.reset()
        return True

    def supprValeurPremier(self, valeur):
        if (self.isVide()):
            return False
        else :
            if (self.tete.equals(valeur)):
                self.supprMaillonTete()
                return self.tete, True
            actuel = self.tete.suivant
            while (actuel.suivant is not None ):
                if (actuel.equals(valeur)):
                    suppr = actuel
                    actuel.precedent.suivant = actuel.suivant
                    actuel.suivant.precedent = actuel.precedent
                    suppr.reset()
                    return self.tete, True
                actuel = actuel.suivant
            return self.tete, False
    
    def supprValeurDernier(self, valeur):
        if (self.isVide()):
            return False
        else:
            if (self.queue.equals(valeur)):
                self.supprMaillonQueue()
                return self.tete, True
            actuel = self.tete
            dernier = None
            while (actuel.suivant is not None ):
                if (actuel.equals(valeur)):
                    dernier = actuel
                actuel = actuel.suivant
            if (dernier is not None):
                if (dernier == self.tete):
                    return self.supprMaillonTete(), True
                else :
                    suppr = actuel
                    dernier.precedent.suivant = dernier.suivant
                    dernier.suivant.precedent = dernier.precedent
                    suppr.reset()
                    return self.tete, True
            return self.tete, False

    def supprValeurTout(self, valeur):
        if (self.isVide()):
            return False
        else:
            flag = False
            actuel = self.tete
            while (actuel is not None):
                suivant = actuel.suivant
                if (actuel.equals(valeur)):
                    if (self.tete == actuel):
                        self.supprMaillonTete()
                        flag = True
                    else:
                        suppr = actuel
                        actuel.precedent.suivant = actuel.suivant
                        actuel.suivant.precedent = actuel.precedent
                        suppr.reset()
                        flag = True
                actuel = suivant
            return self.tete, flag


    def rechercherMaillon(self, maillon : Maillon):
        if (self.isVide()):
            return -1
        rang = 0
        actuel = self.tete
        while(actuel.suivant is not None and actuel is not maillon):
            actuel = actuel.suivant
            rang+=1
        if (actuel.suivant is None):
            return -1
        else :
            return rang

    def rechercherValeurPremier(self, valeur):
        if (self.isVide()):
            return -1
        rang = 0
        actuel = self.tete
        while(actuel.suivant is not None):
            if (actuel.equals(valeur)):
                return rang
            actuel = actuel.suivant
            rang+=1
        return -1
    
    def rechercherValeurDernier(self, valeur):
        if (self.isVide()):
            return -1
        rang = 0
        rangDernier = -1
        actuel = self.tete
        while(actuel.suivant is not None):
            if (actuel.equals(valeur)):
                rangDernier = rang
            actuel = actuel.suivant
            rang+=1
        return rangDernier

    def triListeCroissant(self): #ordre croissant : la tete => la queue (exemple : [1,2,6,7,9]
        if(self.isVide()):
            return
        
        maillon = self.queue
        self.supprMaillonQueue()
        self.triListeCroissant()
        self.insertListeroissant(maillon)
    
    def insertListeroissant(self, maillon : Maillon):
        if(self.isVide() or self.queue.valeur < maillon.valeur):
            self.ajoutMaillonQueue()
            return
        
        temp = self.queue
        self.supprMaillonQueue()
        self.insertListeroissant(maillon)
        self.ajoutMaillonQueue(temp)


    def triListeDecroissant(self): #ordre Decroissant : la queue => la tete (exemple : [9, 7, 5, 4, 2]
        if(self.isVide()):
            return
        
        maillon = self.queue
        self.supprMaillonQueue()
        self.triListeDecroissant()
        self.insertListeDecroissant(maillon)
    
    def insertListeDecroissant(self, maillon : Maillon):
        if(self.isVide() or self.queue.valeur < maillon.valeur):
            self.ajoutMaillonQueue(maillon)
            return
        
        temp = self.queue
        self.supprMaillonQueue()
        self.insertListeDecroissant(maillon)
        self.ajoutMaillonQueue(temp)

    
    def __str__(self):
        if (self.isVide()):
            return "Liste vide"
        else:
            affichage = "(Tete)" + str(self.tete.valeur) 
            temp = self.tete
            while(temp.suivant is not None):
                temp = temp.suivant
                affichage += " -> " + str(temp.valeur)

            affichage += "(Queue)"
            return affichage