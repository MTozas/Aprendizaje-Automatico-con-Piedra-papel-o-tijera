from RPS import player
from RPS_game import quincy, rocky, susan, rex, play

if __name__ == "__main__":
    # Probar 20 partidas contra cada bot
    print("Playing against Quincy")
    play(player, quincy, 20, verbose=True)

    print("\nPlaying against Rocky")
    play(player, rocky, 20, verbose=True)

    print("\nPlaying against Susan")
    play(player, susan, 20, verbose=True)

    print("\nPlaying against Rex")
    play(player, rex, 20, verbose=True)
