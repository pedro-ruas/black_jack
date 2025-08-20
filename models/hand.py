from models.card import Card


class Hand:
    def __init__(self):
        self.cards: list[Card] = []
        self.value: int = 0
        self.aces: int = 0

    def add_card(self, deal_card: Card):
        self.cards.append(deal_card)

        if self.value > 10 and deal_card.rank == "Ace":
            self.value += 1
        else:
            self.value += deal_card.value

    def recalculate_hand(self):
        self.value = self.cards[0].value

    def __str__(self):
        cards_str = [str(card) for card in self.cards]

        return f"{", ".join(cards_str)} \nTotal: {self.value} points.\n"
