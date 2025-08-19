import random

suits = ["Ouros", "Espadas", "Copas", "Paus"]
ranks = ["Dois", "Três", "Quatro", "Cinco", "Seis", "Sete", "Oito", "Nove", "Dez", "Valete", "Rainha", "Rei", "Ás"]
value = {"Dois":2, "Três":3, "Quatro":4, "Cinco":5, "Seis":6, "Sete":7, "Oito":8, "Nove":9, "Dez":10, "Valete":10, "Rainha":10, "Rei":10, "Ás":11}

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank} de {self.suit}"

class Deck:
    def __init__(self):
        self.deck = []
        i = 0
        while i < 2:
            for suit in suits:
                for rank in ranks:
                    self.deck.append(f"{rank} de {suit}") 
            i += 1

    def __str__(self):
        return str(self.deck)+"\n"

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self):
        return self.deck.pop()

class Hand:
    def __init__(self):
        self.cards = []
        self.value = 0
        self.aces = 0

    def add_cards(self, deal_card):
        self.cards.append(deal_card)
        if self.value <= 10 and deal_card.split()[0] == "Ás":
            self.value += value[deal_card.split()[0]]
        elif self.value > 10 and deal_card.split()[0] == "Ás":
            self.value += 1
        else:
            self.value += value[deal_card.split()[0]]

    def recalculate_hand(self):
        self.value = value[self.cards[0].split()[0]]

    def __str__(self):
        return str(self.cards) + f"\nTotal: {self.value} pontos.\n"

class Chips:
    def __init__(self):
        self.total = 100
        self.bet = 0

    def __str__(self):
        return str(self.total) + " fichas disponíveis"

class Player:
    def __init__(self):
        self.hand = Hand()
        self.extra = Hand()
        self.chips = Chips()
        self.playing = True
        self.name = None
        self.surrender = False
        self.handbusted = False
        self.extrabusted = False
        self.blackjacked = False
   
    def take_bet(self):
        while True:
            try:
                self.chips.bet = int(input(f"{self.name}, sua aposta por favor.\n"))
            except:
 #               print("Isso não me parece um valor. Tentaremos novamente, certo? \n")
                continue
            if self.chips.bet > self.chips.total:
                print(f"\nVocê precisará de mais fichas para uma aposta destas. Você possui {self.chips.total} fichas. \n")
                continue
            else:
                print(f"{self.name} coloca {self.chips.bet} ficha(s) na mesa.")
                break
    def bust(self):
        if self.hand.value > 21:
            self.handbusted = True
            stand(self)
            print("Estourou!\n")
        elif self.extra.value > 21:
            self.extrabusted = True
            stand(self)
            print("Estourou!\n")
    def verify_jack(self):
        if len(self.hand.cards) == 2 and self.hand.value == 21:
            self.blackjacked = True
        
deck = Deck()
dealer = Player()
#turn = None
player1 = Player()
player2 = Player()
player3 = Player()
player4 = Player()
player5 = Player()
player6 = Player()
player7 = Player()
players = [player1, player2, player3, player4, player5, player6, player7]
players_names = []
#player = Player()
#moves = {1:stand(player), 2:double(player), 3:split(player), 4:surrender(player), 0:hit(deck,player)}

def hit(deck, player):
    if len(player.extra.cards) > 0:
        while True:
            hand = int(input("Mão inicial(1) ou adicional(2)?"))
            if hand == 1:
                deal_card = deck.deal()
                player.hand.add_cards(deal_card)
                break
            elif hand == 2:
                deal_card = deck.deal()
                player.extra.add_cards(deal_card)
                break
            else:
                continue
    else:
        deal_card = deck.deal()
        player.hand.add_cards(deal_card)
    player.bust()
    
def stand(player):
    player.playing = False

def double(player):
    if player.chips.bet <= player.chips.total/2:
        player.chips.bet *= 2
        hit(deck, player)
        stand(player)
    else:
        print("Você não pode dobrar sua aposta.")

def split(player):
    player.extra.add_cards(player.hand.cards.pop())
    player.hand.recalculate_hand()

    print(f"{player.name} dividiu sua mão.")
    print(f"Mão inicial:\n{player.hand}")
    print(f"Mão adicional:\n{player.extra}")

def surrender(player):
    player.chips.total -= player.chips.bet/2
    player.surrender = True
    stand(player)
    print("Rendeu-se!")

def show_some():
#    print("Sua mão:")
    for player in players:
        if player.name != str() and player.name != None:
            print(player.name)
            print(f"{player.hand}")
        if len(player.extra.cards) > 0:
            print(f"Mão adicional:\n{player.extra}")
    print("Mão do Dealer:")
    print(f"{dealer.hand.cards[0]} e uma carta oculta.\n")

def show_all():
    for player in players:
        if player.name != str() and player.name != None:
            print(f"{player.name}: \n{player.hand}")
    print("Mão do Dealer:")
    print(dealer.hand)

def win_bet(player):
    if player.blackjacked == True and dealer.blackjacked == False:
        player.chips.total += int(player.chips.bet*3/2)
        print(f"Sorte grande, {player.name}! Você tem um BlackJack!")
    elif (player.handbusted == False or player.extrabusted == False) and dealer.handbusted == True:
        player.chips.total += player.chips.bet
        print(f"{player.name} venceu o Dealer.")
    elif player.hand.value > dealer.hand.value and len(dealer.hand.cards) > 0 and player.handbusted == False:
        player.chips.total += player.chips.bet
        print(f"{player.name} venceu o Dealer.")
    elif player.extra.value > dealer.hand.value and len(dealer.hand.cards) > 0 and player.extrabusted == False:
        print(f"{player.name} venceu o Dealer.")

def lose_bet(player):
    if player.handbusted == True and player.extrabusted == True:
        player.chips.total = max((player.chips.total - 2*player.chips.bet), 0)
        print(f"{player.name} perdeu sua aposta.")
    elif player.handbusted == True or (player.hand.value < dealer.hand.value and dealer.handbusted == False and player.surrender == False) or player.extrabusted == True:
        player.chips.total = max((player.chips.total - player.chips.bet), 0)
        print(f"{player.name} perdeu sua aposta.")

def sitting():
    player_entry = None
    while len(players_names) < 7:
        player_entry = input("Quem está jogando? ").title()
        if player_entry != str():
            players_names.append(player_entry)
            print(f"{player_entry} sentou-se à mesa.")
#            print(len(players_names))
        else:
            while True:  
                i = input("Todos estão prontos? S|N").lower()
                if i == "s":
                    break
                elif i == "n":
                    break
                else:
                    continue
            if i == "s":
                break
            elif i == "n":
                continue

    i = 0
    for entry in players_names:
        players[i].name = entry
        i += 1
    print(" ")

def play():
    for player in players:
        if player.name != str() and player.name != None:
            while player.playing == True and player.hand.value < 21:
                if len(player.extra.cards) > 0:
                    print(f"{player.name}\nMão inicial:\n{player.hand}\nMão adicional:\n{player.extra}")
                else:
                    print(f"{player.name}\n{player.hand}")
                if len(player.hand.cards) == 2 and value[player.hand.cards[0].split()[0]] == value[player.hand.cards[1].split()[0]]:
                    while True:
                        try:
                            move = int(input(f"{player.name}, sua jogada: \nComprar(0) | Passar(1) | Dobrar(2) | Dividir(3) | Render-se (4)"))
                            break
                        except:
                            continue
                else: 
                    while True:
                        try:
                            move = int(input(f"{player.name}, sua jogada: \nComprar(0) | Passar(1) | Dobrar(2) | Render-se (4)"))
                            break
                        except:
                            continue
                if move == 0:
                    hit(deck, player)
                elif move == 1:
                    stand(player)
                elif move == 2:
                    double(player)
                elif move == 3:
                    split(player)
                elif move == 4:
                    surrender(player)
                else:
                    continue

def dealer_moves(dealer):
    dealer.verify_jack()
    while dealer.hand.value <= 13:
        hit(deck,dealer)

def Black_Jack():
    new_game = True
    continue_game = False
    while new_game == True:
        global deck
        global dealer
        global player1
        global player2
        global player3 
        global player4
        global player5
        global player6
        global player7
        global players
        global players_names
        deck = Deck()
        dealer = Player()
        player1 = Player()
        player2 = Player()
        player3 = Player()
        player4 = Player()
        player5 = Player()
        player6 = Player()
        player7 = Player()
        players = [player1, player2, player3, player4, player5, player6, player7]
        players_names = []

        print("Você entra num cassino e logo avista uma mesa de Blackjack vazia. \nQuem sabe não está com sorte esta noite? \nO Dealer lhe cumprimenta com um aceno de cabeça e você logo percebe mais pessoas aproximando-se da mesa.\n")

        
        sitting()
        print("Assim que todos sentam-se, começam as apostas da rodada.\n")

        if continue_game == True:
            i = 0
            for entry in players_chips:
                players[i].chips.total = entry
                i += 1

        for player in players:
            if player.name != str() and player.name != None:
                player.take_bet()

        print("\nSem dizer uma única palavra, o Dealer começa a embaralhar e distribuir as cartas.\n")
        
        deck = Deck()
        deck.shuffle()
        for player in players:
            if player.name != str() and player.name != None:
                hit(deck,player)
                hit(deck,player)
        hit(deck,dealer)
        hit(deck,dealer)
        show_some()
        for player in players:
            if player.name != str() and player.name != None:
                player.verify_jack()

        print("O Dealer olha para os jogadores e sinaliza, para que, um a um, façam suas jogadas.\n")

        play()

        print("Após todos jogarem, o Dealer faz suas jogadas e revela sua mão.\n")    
        
        dealer_moves(dealer)
        show_all()
        players_chips = []
        for player in players:
            if player.name != str() and player.name != None:
                win_bet(player)
                lose_bet(player)
                players_chips.append(player.chips.total)
                print(f"Suas fichas: {player.chips.total} restantes.\n")

        while True:
            ask = input("Jogar novamente? S|N").lower()
            if ask == "s":
                new_game = True
                break
            elif ask == "n":
                new_game = False
                break
            else:
                continue
        if new_game == True:
            while True:
                ask2 = input("Manter fichas? S|N").lower()
                if ask2 == "s":
                    continue_game = True
                    break
                elif ask2 == "n":
                    continue_game = False
                    break
                else:
                    continue
if __name__ == "__main__":
   Black_Jack()


# %%


