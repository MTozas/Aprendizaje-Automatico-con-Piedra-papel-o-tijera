import random

# Bots sencillos
def quincy(prev_play):
    return random.choice(["R", "P", "S"])

def rocky(prev_play):
    return "R"

def susan(prev_play):
    return "S"

def rex(prev_play):
    if prev_play == "":
        return random.choice(["R", "P", "S"])
    # Copia el último movimiento del oponente
    return prev_play

# Función para jugar un partido
def play(player1, player2, num_games, verbose=False):
    score1, score2 = 0, 0
    prev1, prev2 = "", ""

    for i in range(num_games):
        move1 = player1(prev2)
        move2 = player2(prev1)

        prev1, prev2 = move1, move2

        # Resultado
        if move1 == move2:
            result = 0
        elif (move1 == "R" and move2 == "S") or (move1 == "P" and move2 == "R") or (move1 == "S" and move2 == "P"):
            result = 1
        else:
            result = 2

        if result == 1:
            score1 += 1
        elif result == 2:
            score2 += 1

        if verbose:
            print(f"Game {i+1}: {move1} vs {move2} ->", end=" ")
            if result == 0:
                print("Draw")
            elif result == 1:
                print("Player1 wins")
            else:
                print("Player2 wins")

    print(f"Final score: Player1 {score1} - Player2 {score2}")
    return score1, score2
