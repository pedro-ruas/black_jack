def hit(player, deck, count=1):
    for _ in range(count):
        if player.has_extra_hand():
            hands = {"1": player.hand, "2": player.extra}

            while True:
                hand = input("(1) Main Hand or (2) Extra Hand?")
                if hand != "1" and hand != "2":
                    continue
                else:
                    deal_card = deck.deal()
                    hands[hand].add_card(deal_card)
                    break

        else:
            deal_card = deck.deal()
            player.hand.add_card(deal_card)
        player.check_hand()
