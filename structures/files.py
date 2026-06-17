from maillon import *

class Files:
    def __init__(self): # (fin) <- [] <- [] <- (debut)
        self.fin = None #on  insere à la fin  de la file
        self.debut = None #on enleve au debut de la file
    
#------------------------------Truc de base-------------------------------------
    def isVide(self):
        if(self.fin is None):
            return True
        return False
    
    def videFile(self):
        self.fin = None
        self.debut = None

    def size(self):
        nb = 0
        actuel = self.debut
        while actuel is not None:
            nb += 1
            actuel = actuel.suivant
        return nb
    
    def copy(self):
        if (self.isVide()):
            return None
        else:
            copie = Files()
            m = self.debut
            for i in range(self.size()):
                copie.enfiler(Maillon(m.valeur))
                m = m.suivant
            return copie
    
    def inverseFile(self):
        prev = None
        courant = self.debut
        self.fin = self.debut  

        while courant is not None:
            suivant = courant.suivant
            courant.suivant = prev
            prev = courant
            courant = suivant

        self.debut = prev
        return self
    

    def enfiler(self, maillon: Maillon):
        maillon.suivant = None
        if self.isVide():
            self.debut = maillon
            self.fin = maillon
        else:
            self.fin.suivant = maillon
            self.fin = maillon

    
    def defiler(self):
        if self.isVide():
            return False
        
        sortant = self.debut
        self.debut = self.debut.suivant
        
        if self.debut is None:  
            self.fin = None
        
        sortant.suivant = None   
        return sortant.reset()
        
#------------------------------Ajout-------------------------------------

    def ajoutMaillonDebut(self, maillon: Maillon):
        if self.isVide():
            self.debut = maillon
            self.fin = maillon
        else:
            maillon.suivant = self.debut
            self.debut = maillon
        return True
    

    def ajoutMaillonRang(self, maillon: Maillon, rang):
        if rang < 0 or rang > self.size():
            return False

        if rang == 0:
            return self.ajoutMaillonDebut(maillon)
        elif rang == self.size():
            self.enfiler(maillon)
            return True
        else:
            tmpFile = Files()
            for _ in range(rang):
                tmpFile.enfiler(self.defiler())
            self.ajoutMaillonDebut(maillon)
            while not tmpFile.isVide():
                self.ajoutMaillonDebut(tmpFile.defiler())
            return True

#------------------------------Supression-------------------------------------

    def supprMaillonFin(self):
        if self.isVide():
            return False  

        if self.debut == self.fin:
            sortant = self.defiler()
            return sortant

        actuel = self.debut
        while actuel.suivant != self.fin:
            actuel = actuel.suivant

        sortant = actuel.suivant
        actuel.suivant = None
        self.fin = actuel
        return sortant
        
    def supprMaillonRang(self, rang):
        if self.isVide():
            return False
        if rang < 0 or rang >= self.size():
            return False

        if rang == 0:  
            return self.defiler()

        if rang == self.size() - 1:  
            return self.supprMaillonFin()

        tmpFile = Files()
        for _ in range(rang):
            tmpFile.enfiler(self.defiler())
        sortant = self.defiler()
        while not tmpFile.isVide():
            self.ajoutMaillonDebut(tmpFile.defiler())
        return sortant

    def supprValeurPremier(self, valeur):
        if self.isVide():
            return False

        sortant = None
        tmpFile = Files()

        while not self.isVide() and sortant is not None:
            courant = self.defiler()
            if courant.valeur == valeur:
                sortant = courant
            else:
                tmpFile.enfiler(courant)

        while not tmpFile.isVide():
            self.ajoutMaillonDebut(tmpFile.defiler())
        return sortant
    
    def supprValeurDernier(self, valeur):
        if (self.isVide()):
            return False
        self.inverseFile()
        res = self.supprValeurPremier(valeur)
        self.inverseFile()
        return res
    

    def supprValeurTout(self, valeur):
        if self.isVide():
            return False

        sortants = []
        tmpFile = Files()

        while not self.isVide():
            courant = self.defiler()
            if courant.valeur == valeur:
                sortants.append(courant)
            else:
                tmpFile.enfiler(courant)

        while not tmpFile.isVide():
            self.enfiler(tmpFile.defiler())

        return sortants

    
#------------------------------Recherche-------------------------------------

    def rechercheMaillon(self, maillon: Maillon):
        if self.isVide():
            return -1

        rang = 0
        actuel = self.debut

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
        actuel = self.debut

        while actuel is not None:
            if actuel.valeur == valeur: 
                return rang
            actuel = actuel.suivant
            rang += 1

        return -1  



        
    def rechercheValeurDernier(self, valeur):
        if self.isVide():
            return -1

        rang = 0
        rangDernier = -1
        actuel = self.debut

        while actuel is not None:
            if actuel.valeur == valeur:  
                rangDernier = rang
            actuel = actuel.suivant
            rang += 1

        return rangDernier  
    
    def rechercheValeurTout(self, valeur):
        if self.isVide():
            return []

        rang = 0
        rangs = []
        actuel = self.debut
   
        while actuel is not None:
            if actuel.valeur == valeur:  
                rangs.append(rang)
            actuel = actuel.suivant
            rang += 1

        return rangs  


#------------------------------Tri-------------------------------------
        
    def triFileCroissant(self):
        if self.isVide():
            return

        maillon = self.defiler()
        self.triFileCroissant()
        self.insertFileCroissant(maillon)


    def insertFileCroissant(self, maillon: Maillon):
        if self.isVide() or self.fin.valeur < maillon.valeur:
            self.enfiler(maillon)
            return

        temp = self.fin
        self.supprMaillonFin() 
        self.insertFileCroissant(maillon)
        self.enfiler(temp)


    
    def triFileDecroissant(self): #ordre decroissant : l'fin => la debut (exemple : [9,6,4,1]
        if(self.isVide()):
            return

        maillon = self.defiler()
        self.triFileDecroissant()
        self.insertFileDecroissant(maillon)

    def insertFileDecroissant(self, maillon : Maillon):
        if self.isVide() or self.fin.valeur > maillon.valeur:
            self.enfiler(maillon)
            return
        
        temp = self.fin
        self.supprMaillonFin()
        self.insertFileDecroissant(maillon)
        self.enfiler(temp)

    def __str__(self):
        
        affichage = "(debut) " + str(self.debut.valeur) 
        temp = self.debut
        while(temp.suivant is not None):
            temp = temp.suivant
            affichage += " <- " + str(temp.valeur)

        affichage += " (fin)"
        return affichage