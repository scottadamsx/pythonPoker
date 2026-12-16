from classes import Card, Deck

def neverCall():

    queen = Card("Queen","Diamond")
    print(queen)


def main():
    
    deck = Deck()
    print(deck.giveCard())
    print(deck.giveCard())
    print(deck.giveCard())

    deck.shuffle()
    print(deck.giveCard())
    print(deck.giveCard())
    print(deck.giveCard())


if __name__ == "__main__":
    main()
