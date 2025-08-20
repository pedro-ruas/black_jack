from models.chips import Chips
from models.hand import Hand
from models.deck import Deck
from utils.moves import hit
import inspect


class Player:
    def __init__(self, name: str):
        self.name = name
        self.hand: Hand = Hand()
        self.extra: Hand = Hand()
        self.chips: Chips = Chips()
        self.playing: bool = True
        self.surrender: bool = False
        self.busted: bool = False
        self.blackjacked: bool = False

    def reset_status(self):
        self.hand = Hand()
        self.extra = Hand()
        self.playing = True
        self.surrender = False
        self.busted = False
        self.blackjacked = False

    def has_extra_hand(self):
        return len(self.extra.cards) > 0

    def show_hands(self, show_all=True):
        print(
            f"{self.name}'s hand: {str(self.hand) if show_all else str(self.hand.cards[0]) + " and a hidden card"}"
        )

        if self.has_extra_hand():
            print(f"second hand: {self.extra}")

    def place_bet(self):
        while True:
            bet = 0
            try:
                bet = int(input(f"{self.name}, your bet, please.\n"))
            except:
                continue
            if not self.chips.bet_chips(bet):
                continue
            else:
                print(f"{self.name} places {bet} chip(s) on the table.")
                break

    def check_hand(self):
        if len(self.hand.cards) == 2 and self.hand.value == 21:
            self.blackjacked = True
            self.stand()

        elif self.hand.value > 21 or self.extra.value > 21:
            self.busted = True
            self.stand()

        return {
            "busted": self.busted,
            "blackjacked": self.blackjacked,
            "value": self.hand.value,
            "extra_value": self.extra.value,
        }

    def buy(self, deck: Deck):
        hit(self, deck)

    def stand(self):
        self.playing = False

    def surrender_move(self):
        self.surrender = True
        self.stand()
        print(f"{self.name} has surrendered this round.")

    def double(self, deck: Deck):
        if self.chips.bet <= self.chips.total / 2:
            self.chips.bet *= 2
            hit(self, deck)
            self.stand()
        else:
            print("You do not have enough chips to double your bet.")

    def split(self):
        self.extra.add_card(self.hand.cards.pop())
        self.hand.recalculate_hand()

        print(f"{self.name} splitted into two hands.")
        print(f"Main hand: {self.hand}")
        print(f"Second hand: {self.extra}\n")

    def get_player_available_moves(self):
        moves = {
            "0": ["hit", self.buy],
            "1": ["stand", self.stand],
            "2": ["surrender", self.surrender_move],
        }

        if self.chips.bet <= self.chips.total / 2:
            moves["3"] = ["double", self.double]

        if (
            not self.has_extra_hand()
            and len(self.hand.cards) == 2
            and self.hand.cards[0].value == self.hand.cards[1].value
        ):
            moves["4"] = ["split", self.split]

        return moves

    def play_round(self, deck: Deck):
        self.check_hand()

        while self.playing and not self.busted and not self.blackjacked:
            self.show_hands()
            moves = self.get_player_available_moves()
            while True:
                try:
                    input_options = [
                        "What is your play?",
                        *(
                            f"({key}) {value[0].capitalize()}"
                            for key, value in moves.items()
                        ),
                    ]

                    input_text = "\n".join(input_options)

                    move = input(f"{input_text}\n")
                    func = moves[move][1]

                    uses_deck = len(inspect.signature(func).parameters) > 0

                    if uses_deck:
                        func(deck)
                    else:
                        func()
                    break

                except:
                    continue
