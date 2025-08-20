from models.player import Player


def check_winner(player: Player, dealer: Player):
    check_conditions = [
        [lambda p, d: not d.busted and p.surrender, -0.5],
        [lambda p, d: p.blackjacked and not d.blackjacked, 3 / 2],
        [lambda p, d: not p.busted and d.busted, 1],
        [lambda p, d: not p.busted and p.hand.value > d.hand.value, 1],
        [lambda p, d: not p.busted and p.extra.value > d.hand.value, 1],
        [lambda p, d: p.busted and not d.busted, -1],
        [lambda p, d: not d.busted and p.hand.value < d.hand.value, -1],
        [lambda p, d: not d.busted and p.extra.value < d.hand.value, -1],
    ]

    for condition, multiplier in check_conditions:
        if condition(player, dealer):
            player.chips.add_chips(player.chips.bet * multiplier)
            return multiplier >= 1
