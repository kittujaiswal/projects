import random

# Snakes and ladders mapping
snakes = {
    16: 6, 47: 26, 49: 11, 56: 53,
    62: 19, 64: 60, 87: 24, 93: 73,
    95: 75, 98: 78
}

ladders = {
    1: 38, 4: 14, 9: 31, 21: 42,
    28: 84, 36: 44, 51: 67, 71: 91,
    80: 100
}

# Player positions
players = {1: 0, 2: 0}

def roll_dice():
    return random.randint(1, 6)

def move_player(player, roll):
    pos = players[player] + roll
    if pos > 100:
        return players[player]  # can't move if overshoots
    
    if pos in ladders:
        print(f"🎉 Player {player} climbed ladder from {pos} → {ladders[pos]}")
        pos = ladders[pos]
    elif pos in snakes:
        print(f"🐍 Player {player} bitten by snake at {pos} → {snakes[pos]}")
        pos = snakes[pos]

    return pos

def play_game():
    turn = 1
    while True:
        input(f"\nPlayer {turn}, press Enter to roll dice... ")
        dice = roll_dice()
        print(f"Player {turn} rolled: {dice}")

        players[turn] = move_player(turn, dice)
        print(f"➡️ Player {turn} is now at {players[turn]}")

        if players[turn] == 100:
            print(f"\n🏆 Player {turn} wins the game! 🎉")
            break

        # Switch player turn
        turn = 2 if turn == 1 else 1

# Run the game
if __name__ == "__main__":
    print("🐍 Welcome to Snake & Ladder 🎲")
    play_game()
