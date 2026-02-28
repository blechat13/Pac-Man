"""
Programme réalisé par Lechat, Baptiste, 1G5
"""
import pygame
from pygame import mixer

#variables du niveau
NB_TILES = 27   #nombre de tiles a chager (ici de 00.png à 26.png) 27 au total !!
TITLE_SIZE=32   #definition du dessin (carré)
largeur=16       #hauteur du niveau
hauteur=16       #largeur du niveau
tiles=[]      #liste d'images tiles
numeroTile=0
#variables de gestion du pacman
pacX=1          #position x y du pacman dans le niveau
pacY=1
compteurBilles=0
vie=3
directionPac=14
#variables de gestion du fantome
FRAMERATE_FANTOME= 30 #vitesse du fantome chiffre elevé = vitesse lente
NB_DEPLACEMENT_FANTOME =63   #le fantome se deplace sur 9 cases
positionFantome=1
frameRateCounterFantome=0
posfX=14     #position initiale du fantome
posfY=4

FRAMERATE_FANTOME2= 30 #vitesse du fantome chiffre elevé = vitesse lente
NB_DEPLACEMENT_FANTOME2 =39   #le fantome se deplace sur 9 cases
positionFantome2=1
frameRateCounterFantome2=0
posfX2=14     #position initiale du fantome
posfY2=4
#definition du niveau

niveau=[[1,5,5,5,5,5,5,5,5,5,5,5,5,5,5,2],
     [6,0,12,12,12,12,12,12,12,12,12,12,12,12,12,6],
     [6,12,1,5,5,2,12,1,5,5,5,5,5,2,12,6],
     [6,12,6,0,0,6,12,3,5,5,5,5,2,6,12,6],
     [6,12,6,0,0,6,12,12,12,12,12,12,6,6,12,6],
     [6,12,3,5,5,4,12,23,5,5,24,12,6,6,12,6],
     [6,12,12,12,12,12,12,12,12,12,12,12,6,6,12,6],
     [6,12,1,5,5,5,2,12,1,5,2,12,3,4,12,6],
     [6,12,6,0,0,0,6,12,6,0,6,12,12,12,12,6],
     [6,12,6,0,0,0,6,12,6,0,3,5,5,2,12,6],
     [6,12,6,0,0,0,6,12,6,0,0,0,0,6,12,6],
     [6,12,6,0,0,0,6,12,3,5,5,5,5,4,12,6],
     [6,12,6,0,0,0,6,12,12,12,12,12,12,12,12,6],
     [6,12,3,5,5,5,4,12,23,5,5,5,5,24,12,6],
     [6,12,12,12,12,12,12,12,12,12,12,12,12,12,12,6],
     [3,5,5,5,5,5,5,5,5,5,5,5,5,5,5,4]]

fantome=[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,12,11,10,9,8,7,6,5,4,0],
     [0,0,0,0,0,0,13,0,0,0,0,0,0,0,3,0],
     [0,0,0,0,0,0,14,0,0,0,0,0,0,0,2,0],
     [0,0,0,0,0,0,15,16,17,18,19,20,0,0,1,0],
     [0,0,0,0,0,0,0,0,0,0,0,21,0,0,62,0],
     [0,32,31,30,29,28,27,26,25,24,23,22,0,0,61,0],
     [0,33,0,0,0,0,0,0,0,0,0,0,0,0,60,0],
     [0,34,0,0,0,0,0,0,0,0,0,0,0,0,59,0],
     [0,35,0,0,0,0,0,0,0,0,0,0,0,0,58,0],
     [0,36,0,0,0,0,0,0,0,0,0,0,0,0,57,0],
     [0,37,0,0,0,0,0,0,0,0,0,0,0,0,56,0],
     [0,38,0,0,0,0,0,48,49,50,51,52,53,54,55,0],
     [0,39,0,0,0,0,0,47,0,0,0,0,0,0,0,0],
     [0,40,41,42,43,44,45,46,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]


fantome2=[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
     [0,13,14,15,16,17,18,0,0,0,0,0,0,0,0,0],
     [0,12,0,0,0,0,19,0,0,0,0,0,0,0,0,0],
     [0,11,0,0,0,0,20,0,0,0,0,0,0,0,0,0],
     [0,10,0,0,0,0,21,0,0,0,0,0,0,0,0,0],
     [0,9,0,0,0,0,22,0,0,0,0,0,0,0,0,0],
     [0,8,0,0,0,0,23,24,0,0,0,0,0,0,0,0],
     [0,7,0,0,0,0,0,25,0,0,0,0,0,0,0,0],
     [0,6,0,0,0,0,0,26,0,0,0,0,0,0,0,0],
     [0,5,0,0,0,0,0,27,0,0,0,0,0,0,0,0],
     [0,4,0,0,0,0,0,28,0,0,0,0,0,0,0,0],
     [0,3,0,0,0,0,0,29,0,0,0,0,0,0,0,0],
     [0,2,0,0,0,0,0,30,0,0,0,0,0,0,0,0],
     [0,1,0,0,0,0,0,31,0,0,0,0,0,0,0,0],
     [0,38,37,36,35,34,33,32,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]


#la taille de la fenetre dépend de la largeur et de la hauteur du niveau
#on rajoute une rangée de 32 pixels en bas de la fentre pour afficher le score d'ou (hauteur +1)
pygame.init()
fenetre = pygame.display.set_mode((largeur*TITLE_SIZE, (hauteur+1)*TITLE_SIZE))
pygame.display.set_caption("Pac-Man")
font = pygame.font.Font('freesansbold.ttf', 20)

def chargetiles(tiles):
    """
    fonction permettant de charger les images tiles dans une liste tiles[]
    """
    for n in range(0,NB_TILES):
        print('data/'+str(n)+'.png')
        tiles.append(pygame.image.load('data/'+str(n)+'.png')) #attention au chemin


def afficheNiveau(niveau):
    """
    affiche le niveau a partir de la liste a deux dimensions niveau[][]
    """
    for y in range(hauteur):
        for x in range(largeur):
            fenetre.blit(tiles[niveau[y][x]],(x*TITLE_SIZE,y*TITLE_SIZE))



def afficheScore(score):
    """
    affiche le score
    """
    scoreAafficher = font.render("Score : " + str(score), True, (0, 255, 0))
    fenetre.blit(scoreAafficher,(240,500))

def afficheVie(vie):
    vieAafficher = font.render("Vies : " + str(vie), True, (0, 255, 0))
    fenetre.blit(vieAafficher,(60,500))

def rechercheFantome(fantome,position): #recherche les coord du fantome dans la liste fantome
    """
    recherche les coordonnées du fantome en fonction du numéro de sa postion dans le parcours
    """
    print(position)                     #la position doit etre dans la liste fantome sinon plantage
    for y in range(hauteur):
        for x in range(largeur):
            if fantome[y][x]==position:
                coodFantome=x,y
    return coodFantome        #les coord du fantome x et y sont dans un tuple coodFantome

def rechercheFantome2(fantome2,position): #recherche les coord du fantome dans la liste fantome
    """
    recherche les coordonnées du fantome en fonction du numéro de sa postion dans le parcours
    """
    print(position)                     #la position doit etre dans la liste fantome sinon plantage
    for y in range(hauteur):
        for x in range(largeur):
            if fantome2[y][x]==position:
                coodFantome2=x,y
    return coodFantome2

def deplaceFantome(fantome):
    """
    Incrémente automatiquement le déplacement du fantome, gère sa vitesse et son affichage
    """
    global frameRateCounterFantome
    global positionFantome
    global posfX,posfY
    if frameRateCounterFantome==FRAMERATE_FANTOME:      #ralenti la viteese du fantome
        posfX,posfY=rechercheFantome(fantome,positionFantome)   #deballage du tuple coordonnées du fantome
        positionFantome+=1
        if positionFantome==NB_DEPLACEMENT_FANTOME:     #un tour est fait donc on passe à la 1ere position
            positionFantome=1
        frameRateCounterFantome=0                       #compteur de vitesse à zero
    fenetre.blit(tiles[20],(posfX * TITLE_SIZE,posfY * TITLE_SIZE))
    frameRateCounterFantome+=1                          #incrémentation du compteur de vitesse

def deplaceFantome2(fantome2):
    """
    Incrémente automatiquement le déplacement du fantome, gère sa vitesse et son affichage
    """
    global frameRateCounterFantome2
    global positionFantome2
    global posfX2,posfY2
    if frameRateCounterFantome2==FRAMERATE_FANTOME2:      #ralenti la viteese du fantome
        posfX2,posfY2=rechercheFantome2(fantome2,positionFantome2)   #deballage du tuple coordonnées du fantome
        positionFantome2+=1
        if positionFantome2==NB_DEPLACEMENT_FANTOME2:     #un tour est fait donc on passe à la 1ere position
            positionFantome2=1
        frameRateCounterFantome2=0                       #compteur de vitesse à zero
    fenetre.blit(tiles[15],(posfX2 * TITLE_SIZE,posfY2 * TITLE_SIZE))
    frameRateCounterFantome2+=1                          #incrémentation du compteur de vitesse

"""
mixer.init()
mixer.music.load('D:/1G5/NSI/Mini projet\Pac-Man\PacMan.mp3')
mixer.music.play()
"""

chargetiles(tiles)              #chargement des images

loop=True
while loop==True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            loop = False            #fermeture de la fenetre (croix rouge)
        elif event.type == pygame.KEYDOWN:  #une touche a été pressée...laquelle ?
            if event.key == pygame.K_UP:    #est-ce la touche UP
                posY = pacY - 1             #on deplace le pacman vituellement
                posX = pacX
                numeroTile = niveau[posY][posX]       #on regarde le numéro du tile
                print("up",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile==13):   #si le tile est une bille ou un fond noir alors le déplacement est possible
                    pacY -= 1
                    directionPac=19                               #on monte donc il faut décrémenter pacY
                    print("deplacement possible",pacX,pacY)
                else:
                        print("deplacement impossible")
            elif event.key == pygame.K_DOWN:  #est-ce la touche DOWN
                posY = pacY + 1
                posX = pacX
                numeroTile = niveau[posY][posX]
                print("down",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile==13):
                    pacY += 1
                    directionPac=17
                    print("deplacement possible",pacX,pacY)
                else:
                    print("deplacement impossible")
            elif event.key == pygame.K_RIGHT:  #est-ce la touche RIGHT
                pass
                posY = pacY              #on deplace le pacman virtuellement
                posX = pacX +1
                numeroTile = niveau[posY][posX]       #on regarde le numéro du tile
                print("right",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile==13):   #si le tile est une bille ou un fond noir alors le déplacement est possible
                    pacX += 1
                    directionPac=14                               #on monte donc il faut décrémenter pacY
                    print("deplacement possible",pacX,pacY)
                else:
                    print("deplacement impossible")

            elif event.key == pygame.K_LEFT:  #est-ce la touche LEFT
                pass
                posY = pacY              #on deplace le pacman vituellement
                posX = pacX -1
                numeroTile = niveau[posY][posX]       #on regarde le numéro du tile
                print("left",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile==13):   #si le tile est une bille ou un fond noir alors le déplacement est possible
                    pacX -= 1
                    directionPac=18                               #on monte donc il faut décrémenter pacY
                    print("deplacement possible",pacX,pacY)
                else:
                    print("deplacement impossible")
            elif event.key == pygame.K_ESCAPE or event.unicode == 'q': #touche q pour quitter
                loop = False
            if (numeroTile==12):  #si le numero du tile est 12 c'est que l'on est sur une nouvelle bille
                compteurBilles+=1   #alors on incrémente le score
                niveau[posY][posX]=0    #et on efface la bille dans le niveau
                print("nouvelle bille")
            else:
                print("fond noir")
            if compteurBilles==88:
                loop=False
                print("Bravo, vous avez gagné!!!")



    if (posfX * TITLE_SIZE,posfY * TITLE_SIZE)==(pacX * TITLE_SIZE,pacY * TITLE_SIZE) or (posfX2 * TITLE_SIZE,posfY2 * TITLE_SIZE)==(pacX * TITLE_SIZE,pacY * TITLE_SIZE) :
        vie=vie-1
        pacX=1
        pacY=1
        fenetre.blit(tiles[14],(pacX * TITLE_SIZE,pacY * TITLE_SIZE))
        print("Vous avez perdu une vie")
    if vie==0:
        print("Dommage, Vous avez perdu!")
        loop = False




    fenetre.fill((0,0,0))   #efface la fenetre
    afficheNiveau(niveau)   #affiche le niveau
    fenetre.blit(tiles[directionPac],(pacX * TITLE_SIZE,pacY * TITLE_SIZE))          #affiche la pacman et le score
    deplaceFantome(fantome) #mettre un commentaire pour desactiver le déplacement du fantome
    deplaceFantome2(fantome2)
    afficheScore(compteurBilles)
    afficheVie(vie)
    pygame.display.update() #mets à jour la fentre graphique
pygame.quit()

