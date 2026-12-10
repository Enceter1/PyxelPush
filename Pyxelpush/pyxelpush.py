import pyxel#Importe la bibliothèque pyxel

taille_tuile = 16 # tuile = case du gameplay
largeur = 240#Largeur et hauteur du jeu
hauteur = 208

couleur_caisse = 4   # Les chiffres correspondent aux couleurs de la bibliothèque pyxel
couleur_mur = 1
couleur_personnage = 15
couleur_caisse_valide = 11
couleur_fond = 6
couleur_cible = 8

def lire_niveau(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        return fichier.read().splitlines()

niveau = [
    lire_niveau("niv1.txt"),
    lire_niveau("niv2.txt"),
    lire_niveau("niv3.txt")
]

class pyxelpush:
    def __init__(self):#Ne sert qu'une fois quand on lance le jeu
        pyxel.init(largeur, hauteur, title="PyxelPush")#Donne les dimensions du jeu et le titre
        self.niveau_actuel = 0 #On commence au niveau 1 (0+1)
        self.jeu_termine = False#Passera a TRUE une fois tous les niveaux gagné
        self.charger_niveau(self.niveau_actuel)#Sert a construire le terrain du jeu
        pyxel.run(self.update, self.draw)#Fait une boucle infini pour:Execute la fonction update pour les touches clavier, déplacement etc, Draw efface et refait le visuel une fois qu'il y a mouvement.
        
    def charger_niveau(self, index):#Self est la globalité du jeu, Index est un paramètre qui reçois le numéro du niveau demandé
        self.mur = set()#Fais une "liste" de chose qui ne doivent pas bouger !
        self.cible = set()#le fait de mettre () permet d'effacer mur et cible du niv précédent
        self.caisse = []#Fais une liste qui peut bouger
        self.personnage = [0, 0] # Sécurité pour que le personnage soit placé en haut à gauche si on oublie @
        self.coups = 0#Met le compteur a 0 entre chaque niveau ou quand on appuie sur R
        grille_texte = niveau[index]
        
        for y, ligne in enumerate(grille_texte):#Parcours txt de haut en bas, enumerate donne les coordonnés vertical car y
            for x, caractere in enumerate(ligne):#Parcours txt de gauche a droite enumerate donne les coordonnés vertical car x
                if caractere == "#":#Si le signe est "#" alors tu t'appel self.mur
                    self.mur.add((x, y))#parenthèse car ne se déplace pas
                elif caractere == ".":
                    self.cible.add((x, y))
                elif caractere == "$":
                    self.caisse.append([x, y])
                elif caractere == "@":
                    self.personnage = [x, y]
                elif caractere == "*":#Devient "*" si la partie commence avec une caisse sur la cible
                    self.cible.add((x, y))#Ces lignes ne sont pas obligatoire ici
                    self.caisse.append([x, y])
                elif caractere == "+":
                    self.cible.add((x, y))
                    self.personnage = [x, y]

    def update(self):#Update sert a gérer la logique du jeu (deplacement, collisions, victoire)
        if self.jeu_termine:#Vérifie que les 3 niveaux soit bien terminé
            if pyxel.btnp(pyxel.KEY_RETURN):# Quand le jeu est terminé il faut appuyer sur Entrée pour recommencer
                self.niveau_actuel = 0#REmet le compteur au premier niveau
                self.jeu_termine = False#Repasse l'état du jeu a non terminé
                self.charger_niveau(0)#Reconstruit le niveau 1
            return#Tant que le jeu est terminé, bloque les deplacement et R

        if pyxel.btnp(pyxel.KEY_R): # Recommence le niveau en appuyant sur R
            self.charger_niveau(self.niveau_actuel)#Charge le niveau actuel pour recommancer
            return

        dx, dy = 0, 0#On leur donne 0 en valeur (d = déplacement)
        if pyxel.btnp(pyxel.KEY_UP): # btnp, le P sert à se déplacer de case en case, sans le p le personnage irait au bout de la direction indiquée
            dy = -1
        elif pyxel.btnp(pyxel.KEY_DOWN):
            dy = 1#dy=vertical si on presse flèche du bas dy=1 est une case vers le bas
        elif pyxel.btnp(pyxel.KEY_RIGHT):
            dx = 1#dx=horizontal si on presse flèche de droite dx=1 est une case vers la droite
        elif pyxel.btnp(pyxel.KEY_LEFT):
            dx = -1

        if dx == 0 and dy == 0:#Si aucune flèche n'a était pressé, le perso ne bouge pas
            return
            
        self.deplacer_personnage(dx, dy)#Calcul pour voir si il y un obstacle ou une caisse 
        
    def deplacer_personnage(self, dx, dy): # Calcule la case ciblé voir si elle est libre
        nx = self.personnage[0] + dx#Ajoute 1 a la position x(horizontal) au personnage
        ny = self.personnage[1] + dy#Pareil mais a la vertical
        
        if (nx, ny) in self.mur: # Si le joueur avance contre un mur:
            return               # return alors annule le déplacement et le perso ne bouge pas
        
        if [nx, ny] in self.caisse: # S'il y a une caisse sur la prochaine case:
            nnx = nx + dx           # On regarde encore une case après pour voir où irait la caisse
            nny = ny + dy
            
            if (nnx, nny) in self.mur or [nnx, nny] in self.caisse: # S'il y a un mur ou une autre caisse après la caisse que l'on veut pousser:
                return                                               # On annule et rien ne se passe
            
            index_caisse = self.caisse.index([nx, ny]) # Cherche quelle caisse de la liste est ciblée par le perso
            self.caisse[index_caisse] = [nnx, nny]     # Remplace ses coordonnées de base par la nouvelle
            
        self.personnage = [nx, ny] # Met la position du perso à jour
        self.coups += 1            # Ajoute 1 au compteur de pas
        self.verifier_victoire()   # Vérifie si le mouvement fait terminer le niveau
    
    def verifier_victoire(self):
        caisse_ok = all((cx, cy) in self.cible for cx, cy in self.caisse) # Est-ce que chaque caisse est bien positionnée sur la cible ?
        # all(..) est une fonction Python qui renvoie Vrai si la condition est vraie pour TOUS les éléments
        if caisse_ok:
            self.niveau_actuel += 1 # Passe au niveau suivant
            
            if self.niveau_actuel < len(niveau): # S'il y a encore un niveau suivant alors:
                self.charger_niveau(self.niveau_actuel) # On charge le niveau suivant
            else:
                self.jeu_termine = True # Sinon on a fini tous les niveaux
    
    def draw(self):
        pyxel.cls(couleur_fond) # Efface tout le fond pour le mettre à la bonne couleur
        
        if self.jeu_termine: # Si le jeu est terminé (True)
            pyxel.text(70, 80, "Bravo vous avez gagne !", 10) # On choisit les coordonnées et la couleur du texte
            pyxel.text(55, 95, "Appuyer sur ENTREE pour rejouer", 9)
            return
        
        for cx, cy in self.cible: # Parcourt la liste de cibles pour voir leurs coordonnées
            pyxel.rect(cx * taille_tuile + 4, cy * taille_tuile + 4, 8, 8, couleur_cible)
            # pyxel.rect trace un rectangle plein
            # Convertit les coordonnées de la grille en px réels
            # +4 pour pas que ce soit en haut à gauche (4px vers droite, 4px vers bas)
            # 4, 8, 8, 4 pousse de 4px à droite (pour vide à gauche et droite)
            # et du coup vu que c'est 16px il y a 4 de vide à droite puis 8, 8 largeur, hauteur du carré
        
        for mx, my in self.mur: # Cherche les coordonnées de tous les murs "#"
            pyxel.rect(mx * taille_tuile, my * taille_tuile, taille_tuile, taille_tuile, couleur_mur)
            # Dessine un carré plein qui prend toute la tuile avec sa couleur
            pyxel.rectb(mx * taille_tuile, my * taille_tuile, taille_tuile, taille_tuile, 0)
            # Permet de faire un cadre de 1px autour de "#" pour donner un effet de petite séparation
            
        for cx, cy in self.caisse:
            if (cx, cy) in self.cible: # Si une caisse est dans cible alors:
                couleur = couleur_caisse_valide # Caisse couleur valide
            else:
                couleur = couleur_caisse # Sinon couleur caisse de base
            pyxel.rect(cx * taille_tuile + 1, cy * taille_tuile + 1, taille_tuile - 2, taille_tuile - 2, couleur)
            # Décale le coin haut gauche de 1px, retire 2px à la case en largeur puis hauteur
                    
        px, py = self.personnage # Crée un cercle pour le personnage
        rayon = 6
        pyxel.circ(px * taille_tuile + 8, py * taille_tuile + 8, rayon, couleur_personnage)
        # Place le centre du perso à 8px du bord gauche puis du bord haut, on ajoute le rayon donc 8+8=16px
        
        pyxel.rect(0, 192, largeur, 16, 0)
        # Fait une bande noire en bas de l'écran
        # 0 commence tout à gauche de la fenêtre
        # 192 pour commencer la bordure du cadre juste sous le jeu car j'ai fait 12 lignes de haut donc 12*16px=192px
        # On lui fait prendre toute la largeur de l'écran
        # On lui donne 16px d'épaisseur car on a mis hauteur 208 donc 192 (jeu) + 16 (encadré en bas) = 208
        # Puis on lui donne une couleur
        
        infos = f"Niveau:{self.niveau_actuel + 1}/{len(niveau)} Coups:{self.coups} [R]eset"
        pyxel.text(10, 197, infos, 7) # Affiche le niveau, le nombre de coups et la touche Reset en bas de l'écran

pyxelpush() # Lance le jeu