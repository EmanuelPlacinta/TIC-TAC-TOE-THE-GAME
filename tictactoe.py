import random

empty_case = " "

board = []
for i in range(9) :
    board.append(empty_case)

def ordinateur(current_board, empty_marker):
    
    available_moves = []
    for i in range(len(current_board)):
        if current_board[i] == empty_marker:
            available_moves.append(i)
    
    if available_moves:
        choice_index = random.choice(available_moves)
        print(f"L'Ordinateur (O) choisit la case {choice_index + 1}.")
        return choice_index
    else:
        return -1


def jeu(mode_ia=False):
    board = [empty_case] * 9
    
    player = "X"
    while True:
        
        choice_index = -1
        
        
        if player == "X" or (player == "O" and mode_ia == False): 
            player_choice = 0
            while player_choice < 1 or player_choice > 9 or board[player_choice - 1] != empty_case:
                try:
                    player_choice = int(input(f"Joueur {player}, entrez une case entre 1 et 9 : "))
                except ValueError:
                    print("Veuillez entrer un nombre valide.")
                    continue
                if player_choice >= 1 and player_choice <= 9 and board[player_choice - 1] != empty_case:
                    print(f"La case {player_choice} est déjà prise. Choisissez une autre case.")
                    
            choice_index = player_choice - 1
            
        elif player == "O" and mode_ia == True:
            choice_index = ordinateur(board, empty_case)
        
     
        if choice_index == -1:
             print("Match Nul ! Le plateau est complet.")
             break

        board [choice_index] = player 

        for i in range (9) :
            print(board[i], end=" ")
            if i % 3 == 2 :
                print("")

        if empty_case != board[0] == board[1] == board[2] \
        or empty_case != board[3] == board[4] == board[5] \
        or empty_case != board[6] == board[7] == board[8] \
        or empty_case != board[0] == board[3] == board[6] \
        or empty_case != board[1] == board[4] == board[7] \
        or empty_case != board[2] == board[5] == board[8] \
        or empty_case != board[0] == board[4] == board[8] \
        or empty_case != board[2] == board[4] == board[6] :
            print("Le joueur", player, "gagne la partie !")
            break
            
        if empty_case not in board:
            print("Match Nul ! Le plateau est complet.")
            break

        if player == "X":
            player = "O"
        else : 
            player = "X"


choice = ""
while True:
    print("|---- Menu ----|")
    print (" -1) Mode 1 vs 1")
    print (" -2) Contre Ordinateur")
    print (" -3) Quitter")
    print("|--------------|")

    try:
        choice = int(input("|-Choix mode de jeu : "))
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        continue

    if (choice == 1):
        jeu(mode_ia=False)
    elif (choice == 2):
        jeu(mode_ia=True)
    elif (choice == 3):
        print("Merci d'avoir joué. Au revoir 👋")
        break
    else:
        print("Choix invalide. Veuillez réessayer.")