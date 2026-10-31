import random
from dataclasses import dataclass, field
from enum import Enum


class Suit(Enum):
    CLUBS = "CLUBS"
    DIAMONDS = "DIAMONDS"
    HEARTS = "HEARTS"
    SPADES = "SPADES"


class Rank(Enum):
    A = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    J = 11
    Q = 12
    K = 13


@dataclass
class Card:
    suit: Suit
    rank: Rank

    def __str__(self):
        # f-string escaping: "{{" -> literal "{", "}}" -> literal "}"
        # Example output: {1:CLUBS}
        return f"{{{self.rank.value}:{self.suit.value}}}"

    __repr__ = __str__


@dataclass
class Deck:
    cards: list = field(
        default_factory=lambda: [Card(s, r) for s in Suit for r in Rank]
    )

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, playerCount):
        # The slice syntax is list[start:stop:step].
        # With i::playerCount, the stop is left empty (meaning “to the end”), so it reads: start at index i, then take every playerCount-th card.
        return [self.cards[i::playerCount] for i in range(playerCount)]


@dataclass
class Player:
    id: int
    hand: list = field(default_factory=list)

    def sortHand(self):
        self.hand.sort(key=lambda c: (c.suit.value, c.rank.value))


@dataclass
class Game:
    players: list
    deck: Deck

    def dealAndSortHands(self):
        self.deck.shuffle()
        hands = self.deck.deal(len(self.players))
        for p, hand in zip(self.players, hands):
            p.hand = hand
            p.sortHand()
            print(f"Player {p.id}: {len(p.hand)} cards")
            print(f"Player {p.id}: {p.hand}")


if __name__ == "__main__":
    players = [Player(i) for i in range(1, 5)]
    game = Game(players, Deck())
    game.dealAndSortHands()
