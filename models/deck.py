import random
from data.cards_data import suits, card_values
from models.card import Card


class Deck:
    def __init__(self):
        self.cards = []
        i = 0
        while i < 2:
            for suit in suits:
                for rank in card_values.keys():
                    self.cards.append(Card(suit, rank))
            i += 1

    def __str__(self):
        return str(self.cards) + "\n"

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()
