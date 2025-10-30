import random

# Guardar historial del oponente
opponent_history = []

def player(prev_play):
    global opponent_history
    if prev_play != "":
        opponent_history.append(prev_play)

    # Estrategia simple: ganar al último movimiento del oponente
    if not opponent_history:
        return random.choice(["R", "P", "S"])
    
    last = opponent_history[-1]
    if last == "R":
        return "P"
    elif last == "P":
        return "S"
    else:
        return "R"
