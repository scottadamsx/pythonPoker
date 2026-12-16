import random


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        if self.rank == 11:
            return (f"Jack of {self.suit}'s")
        elif self.rank == 12:
            return (f"Queen of {self.suit}'s")
        elif self.rank == 13:
            return (f"King of {self.suit}'s")
        else:
            return (f"{self.rank} of {self.suit}'s")



class Player:
    def __init__(self, name, chips=1000):
        self.name = name
        self.chips = chips
        self.chipsInPot = 0
        self.hand = []
        self.folded = False
        
    def __str__(self):
        return self.name

    def betChips(self,chips):
        self.chips -= chips

    def winPot(self, pot):
        self.chips += pot

    def takeTurn(self):
        print("1. fold")
        print("2. Call")
        print("3. raise")
        option = int(input("choose one: "))

        if option == 1:
            return "fold"
        elif option == 2:
            return "call"
        elif option == 3:
            return "raise"

    
class Bot:
    def __init__(self, name, chips=1000):
        self.name = name
        self.chips = chips
        self.chipsInPot = 0
        self.hand = []
        self.folded = False
        
    def __str__(self):
        return self.name

    def betChips(self,chips):
        self.chips -= chips

    def winPot(self, pot):
        self.chips += pot

    def takeTurn(self):
        decisions = (1,2,2,2,2,3)
        decision = random.choice(decisions)
        if decision == 1:
            return "fold"
        elif decision == 2:
            return "call"
        elif decision == 3:
            return "raise"
    


class Deck:
    # creates the deck
    def __init__(self):
        self.cards = []
        suits = ["Heart","Spade","Diamond","Club"]
        ranks = [1,2,3,4,5,6,7,8,9,10,11,12,13]
        #for each suit, create 13 cards
        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(rank,suit))
 
    def giveCard(self):
        return self.cards.pop()

    def shuffle(self):
        random.shuffle(self.cards)