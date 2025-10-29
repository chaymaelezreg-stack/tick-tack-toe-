1
plateau = [" "] * 9
joueur = "X"
# creer la grille
def afficher():
    print(f"{plateau[0]}|{plateau[1]}|{plateau[2]}")
    print("-+-+-")
    print(f"{plateau[3]}|{plateau[4]}|{plateau[5]}")
    print("-+-+-")
    print(f"{plateau[6]}|{plateau[7]}|{plateau[8]}")
    print()

 # les lignes diagoonales verticales et horizontale dans lesquels il gagne 
def gagne(s):
    lignes = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    # pour chaque combinaison l dans cette liste au dessus regarde s
    # si les 3 cases sont identiques 
    for l in lignes:
        if plateau[l[0]] == plateau[l[1]] == plateau[l[2]] == s:
            return True
    return False





# proposer au joueur de d entrer un signe dans une case
for tour in range(9):
    afficher()
    choix = int(input(f"Joueur {joueur}, choisis une case (1-9) : ")) - 1
# verifier que la case est vide
    if plateau[choix] != " ":
        print("Case déjà prise !")
        continue
    plateau[choix] = joueur

    if gagne(joueur):
        afficher()
        print(f"🎉 Joueur {joueur} gagne !")
        break
# pour changer a chaque fois le joueur 
    joueur = "O" if joueur == "X" else "X"
else:
    afficher()
    print("🤝 Match nul !")



        


    
