from models.deck import Deck
from models.player import Player
from utils.moves import hit
from utils.bets import check_winner
from utils.console import clear_console

dealer_name = "Bob, the dealer"
max_players = 7


class BlackJack:
    def __init__(self):
        self.deck: Deck = Deck()
        self.dealer: Player = Player(dealer_name)
        self.players: list[Player] = []
        self.play: bool = True
        self.keep_last_game: bool = False

    def sit_players(self):
        if self.keep_last_game:
            for player in self.players:
                player.reset_status()
            self.dealer.reset_status()

        ready = self.keep_last_game
        while len(self.players) < max_players and not ready:
            player = input(f"Who is playing tonight? ({max_players - len(self.players)} sits left) ")
            if player != str():
                self.players.append(Player(player))
                print(f"{player} has sit.\n")
            else:
                while True:
                    i = input("Is everyone ready? (Y|N) ").lower()
                    if i == "y" or i == "n":
                        ready = i == "y"
                        break

    def place_players_bets(self):
        print("Now that everyone is here, place your bets.")

        for player in self.players:
            player.place_bet()
            print("\n")

    def deal_cards(self):
        cards_per_player = 2
        for player in self.players:
            hit(player, self.deck, cards_per_player)
        hit(self.dealer, self.deck, cards_per_player)

    def dealer_play(self):
        self.dealer.check_hand()
        dealer_safe_hand_value = 13
        while self.dealer.hand.value <= dealer_safe_hand_value:
            hit(self.dealer, self.deck)

    def show_cards(self, show_all_dealers_cards=False):
        for player in self.players:
            player.show_hands()
        self.dealer.show_hands(show_all=show_all_dealers_cards)

    def check_players_scores(self):
        for player in self.players:
            player.check_hand()

    def check_dealer_score(self):
        hand = self.dealer.check_hand()
        return hand["blackjacked"]

    def play_round(self):
        for player in self.players:
            player.play_round(self.deck)

    def check_winners(self):
        for player in self.players:
            win = check_winner(player, self.dealer)
            print(
                f"{player.name} {"busted!" if player.busted else "jackpot!" if player.blackjacked else "beat the dealer." if win else "lost his bet."} Total chips: {player.chips.total}\n"
            )

    def play_game(self):
        while self.play:
            print(
                "As soon as you enter the casino, an empty Blackjack table catches your eye. \nWho knows? Maybe it's your luck night. \nThe dealer gives you a nod and a warm smile. \nYou decide to join him, and so decided others around you.\n"
            )

            self.sit_players()
            print("\n\n")

            self.place_players_bets()

            print(
                "\n\nSuddenly, the dealer's expression changes to a serious one. \nWithout saying a single word, he starts to shuffle and give cars with mastery.\n"
            )

            self.deck.shuffle()
            self.deal_cards()
            self.show_cards()
            self.check_players_scores()
            self.check_dealer_score()

            print(f"\n\n{self.dealer.name} looks at each player and asks for their play.\n")

            self.play_round()

            print(
                f"\n\nAfter everyone has played, {self.dealer.name} makes his moves and reveals his hand."
            )

            self.dealer_play()
            self.show_cards(show_all_dealers_cards=True)
            self.check_winners()

            while True:
                play_again = input("Play another round? (Y|N)").lower()
                if play_again == "y" or play_again == "n":
                    self.play = play_again == "y"
                    break

            if self.play:
                while True:
                    keep_players = input(
                        "Keep the previous players and chips? (Y|N)"
                    ).lower()
                    if keep_players == "y" or keep_players == "n":
                        self.keep_last_game = keep_players == "y"
                        clear_console()
                        break
