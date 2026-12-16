from classes import Player, Deck

def game(players, deck):
    pass



class Round:
    def __init__(self,players):
        self.board = []
        self.pot = 0
        self.chipsToPlay = 0
        self.deck = Deck()
        self.players = players

    def fold(self, player):
        self.players.remove(player)
        print(f"{player} has folded!")

    def call(self, player):
        chipsToCall = self.chipsToPlay - player.chipsInPot
        if chipsToCall > 0:
            player.betChips(chipsToCall)
            self.pot += chipsToCall
            print(f"{player} called for {chipsToCall}")
        else:
            print("line 26 ERROR")

    def raiseBet(self,player,chips):
        self.pot += chips
        player.betChips(chips)


    def printValues(self):
        print(self.players)
        print("pot",self.pot)




    


def playRound(players):

    round = Round(players)
    # initialize deck and shuffle
    round.deck.shuffle()
    
    # give each player all a card
    for player in players:
        player.hand.append(round.deck.giveCard())
    # give them all a second card
    for player in players:
        player.hand.append(round.deck.giveCard())

    

    # round of betting
    for player in players:
        for card in player.hand:
            print(card)
        action = player.takeTurn()
        if action == "call":
            round.call(player)
        elif action == "fold":
            round.fold(player)
        elif action == "raise":
            print("raise not yet coded")

    # burn 
    round.deck.giveCard()

    # flop 
    i = 0
    while i < 3:
        round.board.append(round.deck.giveCard())


    print(f"after the flop the board is {round.board}")


    # round of betting
    for player in players:
        action = player.takeTurn()
        if action == "call":
            round.call(player)
        elif action == "fold":
            round.fold(player)
        elif action == "raise":
            print("raise not yet coded")



    #burn
    round.deck.giveCard()

    # turn 
    round.board.append(round.deck.giveCard())
    print(f"after the turn the board is {round.board}")

    # round of betting
    for player in players:
        action = player.takeTurn()
        if action == "call":
            round.call(player)
        elif action == "fold":
            round.fold(player)
        elif action == "raise":
            print("raise not yet coded")

    round.board.append(round.deck.giveCard())
    print(f"after the river the board is {round.board}")


    


