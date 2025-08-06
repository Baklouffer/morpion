

import random
import tkinter as tk


def placer_coup(grille,ligne,colonne,symbole):
    if grille[ligne][colonne]=="-":
        grille[ligne][colonne]=symbole
        return True
    else:
        print("case deja prise")
        return False
    
def creer_grille():
    return [["-" for i in range(3)]for j in range(3)]

def afficher_grille(grille):
    print()
    for lignes in grille:
        for cases in lignes:
            print(cases,end=" ")
        print()
    print()        
def verifier_victoire(grille,symbole):
    for i in range(3):
        if all(grille[i][j]==symbole for j in range(3)) or all(grille[j][i]==symbole for j in range(3)):
            return True
    if all(grille[i][i]==symbole for i in range(3)) or all(grille[i][2-i]==symbole for i in range(3)):
        return True
    return False
def verifier_match_nul(grille):
    for lignes in grille:
        if "-" in lignes:
            return False
    return True
# maniere plus rapide
#  def verifier match nul(grille):
#     return all(grille[i][j]!="-" for i in range(3) for j in range(3))

def lancer_partie_2j():
    grille=creer_grille()
    joueur="x"
    while True: 
        print("Tour du joueur ",joueur)
        try:
            ligne = int(input("quelle ligne voudriez vous"))-1
            if ligne>2 or ligne<0:
                print("entre 1 et 3")
                continue
            colonne = int(input("quelle colonne voudriez vous"))-1
            if colonne>2 or colonne<0:
                print("entre 1 et 3")
                continue
        except ValueError:
            print("entrée invalide")
            continue
        
        
        
        if not placer_coup(grille,ligne,colonne,joueur): # continue permet de refaire la boucle
            continue
        afficher_grille(grille)
        if verifier_victoire(grille,joueur):
            print(joueur,"vous avez gagné")
            break
        if verifier_match_nul(grille):
            break
        if joueur=="x":
            joueur="o"
        else: 
            joueur="x"
def coup_aléatoire(grille):
    coordonnées=[]
    for ligne in range(3):
        for colonne in range(3):
            if grille[ligne][colonne]=="-":
                coordonnées.append((ligne,colonne))
    return random.choice(coordonnées)

#avec ordi
def lancer_partie_bot():
    grille=creer_grille()
    while True: 
        print("Tour du joueur x")
        
        try:
            ligne = int(input("quelle ligne voudriez vous"))-1
            if ligne>2 or ligne<0:
                print("entre 1 et 3")
                continue
            colonne = int(input("quelle colonne voudriez vous"))-1
            if colonne>2 or colonne<0:
                print("entre 1 et 3")
                continue
        except ValueError:
            print("entrée invalide")
            continue
        
        
        
        if not placer_coup(grille,ligne,colonne,"x"): # continue permet de refaire la boucle
            continue
        afficher_grille(grille)
        if verifier_victoire(grille,"x"):
            print("joueur x vous avez gagné")
            break
        if verifier_match_nul(grille):
            print("match nul")
            break
        print("tour de l'ordinateur")
        ligne,colonne=coup_aléatoire(grille)
        placer_coup(grille,ligne,colonne,"o")

        if verifier_victoire(grille,"o"):
            print("joueur o vous avez gagné")
            afficher_grille(grille)
            break
        if verifier_match_nul(grille):
            break
        afficher_grille(grille)
#algo minimax
def minimax(grille,joueur):
    if verifier_victoire(grille,"o"):
        return 1
    elif verifier_victoire(grille,"x"):
        return -1 
    elif verifier_match_nul(grille):
        return 0
    else:
        if joueur == "o":
            s= -float("inf")
            for lignes in range(3):
                for cases in range(3):
                    if grille[lignes][cases]=="-":
                        grille[lignes][cases]="o"
                        v= minimax(grille,"x")
                        grille[lignes][cases]="-"
                        s=max(s,v)
            return s            
        if joueur == "x":
            s= float("inf")
            for lignes in range(3):
                for cases in range(3):
                    if grille[lignes][cases]=="-":
                        grille[lignes][cases]="x"
                        v= minimax(grille,"o")
                        grille[lignes][cases]="-"
                        s=min(s,v)
            return s


#trouver le meilleur coup pour l'ordi
def meilleur_coup(grille):
    s=-float("inf")
    coordonées = None
    for lignes in range(3):
        for colonnes in range(3):
            if grille[lignes][colonnes]=="-":
                grille[lignes][colonnes]="o"
                v= minimax(grille,"x")
                grille[lignes][colonnes]="-"
                #s=max(s,v)
                if v > s:
                    s = v 
                    coordonnées=(lignes,colonnes)
    return coordonnées

## morpion x minimax
#avec lordinateur
def lancer_partie_ia():
    grille=creer_grille()
    while True: 
        afficher_grille(grille)
        print("Tour du joueur x")
        
        try:
            ligne = int(input("quelle ligne voudriez vous"))-1
            colonne = int(input("quelle colonne voudriez vous"))-1
        except ValueError:
            print("entrée invalide")
            continue
        if ligne>2 or ligne<0:
            print("entre 1 et 3")
            continue
        if colonne>2 or colonne<0:
            print("entre 1 et 3")
            continue
        
        
        
        if not placer_coup(grille,ligne,colonne,"x"): # continue permet de refaire la boucle
            continue
        afficher_grille(grille)
        if verifier_victoire(grille,"x"):
            print("joueur x vous avez gagné")
            break
        if verifier_match_nul(grille):
            afficher_grille(grille)
            break
        print("tour de l'ordinateur")
        ligne,colonne=meilleur_coup(grille)
        placer_coup(grille,ligne,colonne,"o")

        if verifier_victoire(grille,"o"):
            afficher_grille(grille)
            print("joueur o vous avez gagné")
            break
        if verifier_match_nul(grille):
            afficher_grille(grille)
            print("match nul")
            break




    

#Variables globales
score={"X":0,"O":0}
grille=None
joueur_actuel=None
mode_de_jeu=None
boutons=[]
fenetre=None

def nettoyer_fenetre():
    for i in fenetre.winfo_children():
        i.destroy()

def afficher_score(score):
    return f"Score - X : {score['X']}| O : {score['O']}"

def creer_menu():
    global score,fenetre
    score["X"],score["O"]=0,0
    nettoyer_fenetre()
    frame = tk.Frame(fenetre)
    frame.pack(pady=30)
    label=tk.Label(fenetre , text="Bienvenue au morpion",font=("Arial",20,"bold")).pack(pady=10)

    tk.Button(frame,text="jouer a 2 joueurs",command=lambda: initialiser_jeu("2j"),width=30).pack(pady=5)
    tk.Button(frame,text="Jouer contre un bot(nul)",command=lambda:initialiser_jeu("bot"),width=30).pack(pady=5)
    tk.Button(frame,text="Jouer contre un bot(fort)",command=lambda:initialiser_jeu("ia"),width=30).pack(pady=5)
    tk.Button(frame,text="Quitter",command=quit,width=30).pack(pady=5)




def initialiser_jeu(mode):
    global joueur_actuel,grille,mode_de_jeu,boutons
    grille=creer_grille()
    joueur_actuel="X"
    mode_de_jeu=mode
    boutons=[]
    nettoyer_fenetre()
    label=tk.Label(fenetre,text=afficher_score(score),font=("Arial",12)).grid(row=0,column=0,columnspan=3,pady=10)
    for i in range(3):
        for j in range(3):
            b=tk.Button(fenetre,text=" ",command=lambda i=i, j=j: jouer_coup(i,j))
            b.grid(row=i+1, column=j)
            boutons.append(b)

def jouer_coup(i,j):
    global joueur_actuel,grille,score
    if grille[i][j]!="-":
        return
    
    index = i *3+ j
    grille[i][j]=joueur_actuel
    boutons[index].config(text=joueur_actuel,state="disabled")

    if verifier_victoire(grille,joueur_actuel):
        score[joueur_actuel] +=1
        afficher_page_fin(f"{joueur_actuel} a gagné")
        return
    elif verifier_match_nul(grille):
        afficher_page_fin("match nul !")
        return
    
    joueur_actuel = "O" if joueur_actuel == "X" else "X"


    if mode_de_jeu == "bot" and joueur_actuel == "O":
        fenetre.after(500, jouer_ordi_alea)
    elif mode_de_jeu == "ia" and joueur_actuel == "O":
        fenetre.after(500,jouer_ordi_ia)

def jouer_ordi_alea():
    coups=[(i,j) for i in range(3) for j in range(3) if grille[i][j]=="-"]
    if coups:
        i,j = random.choice(coups)
        jouer_coup(i,j)
def jouer_ordi_ia():
    i,j = meilleur_coup(grille)
    jouer_coup(i,j)

def afficher_page_fin(message):
    nettoyer_fenetre()

    frame = tk.Frame(fenetre)
    frame.pack(pady=30)

    tk.Label(frame,text=message, font=("Arial",18,"bold")).pack(pady=10)

    tk.Label(frame,text=afficher_score(score),font=("Arial",12)).pack(pady=5)

    tk.Button(frame,text="Rejouer",command=lambda : initialiser_jeu(mode_de_jeu),width=20).pack(pady=5)
    tk.Button(frame,text="Menu Principal",command=creer_menu,width=20).pack(pady=5)
    tk.Button(frame,text="Quitter",command=fenetre.quit,width=20).pack(pady=5)
    

fenetre=tk.Tk()
fenetre.title("Morpion")
fenetre.geometry("1000x500")
creer_menu()
fenetre.mainloop()
