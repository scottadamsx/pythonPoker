from classes import Card, Deck, Bot, Player
from game import playRound
def neverCall():

    queen = Card(12,"Diamond")
    print(queen)


def main():

    players = []
    # ask for player name
    playerName = input("WHat is your name: ")
    players.append(Player(playerName))
    bots = int(input("how many bots would you like"))
    if bots == 2:
        players.append(Bot("steven"))
        players.append(Bot("Alex"))

    playRound(players)
        


if __name__ == "__main__":
    main()
