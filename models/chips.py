initial_total = 100
initial_bet = 0


class Chips:
    def __init__(self):
        self.total = initial_total
        self.bet = initial_bet

    def __str__(self):
        return f"{self.total} available chips"

    def bet_chips(self, bet: int):
        if self.total < bet:
            print(
                f"\nFor a bet like that, you will need more chips! You have: {self.total} chips left. \n"
            )
            return False

        self.bet = bet
        return True

    def add_chips(self, chips: int):
        self.total += chips

    def remove_chips(self, chips: int):
        self.total -= chips

    def reset(self):
        self.total = initial_total
        self.bet = initial_bet
