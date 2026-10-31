# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6977f6c391e8f239329f44db/practice?questionId=6986db08fedd959e9aa443ca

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
        return [self.cards[i::playerCount] for i in range(playerCount)]


@dataclass
class Player:
    id: int
    hand: list = field(default_factory=list)

    def sortHand(self):
        self.hand.sort(key=lambda c: (c.suit.value, c.rank.value))

    # NEW: follow the lead suit if possible, otherwise play anything
    def playCard(self, leadSuit=None):
        valid = [c for c in self.hand if c.suit == leadSuit] or self.hand
        card = random.choice(valid)
        self.hand.remove(card)
        return card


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

    # NEW
    def playTrickRounds(self):
        n = len(self.players)
        starterIdx = 0
        for r in range(len(self.players[0].hand)):
            print(f"\n=== Round {r + 1} ===")
            playerPositions = [(starterIdx + i) % n for i in range(n)]
            trick = []
            for idx in playerPositions:
                p = self.players[idx]
                card = p.playCard(trick[0].suit if trick else None)
                print(f"Player {p.id} played {card}")
                trick.append(card)

            starterIdx = self.determineTrickWinner(playerPositions, trick)
            print(f"Player {self.players[starterIdx].id} wins the round")

    # NEW: highest card of the lead suit wins; returns the winner's player index
    def determineTrickWinner(self, playerPositions, trick):
        leadSuit = trick[0].suit
        winnerPos = max(
            (i for i in range(len(trick)) if trick[i].suit == leadSuit),
            key=lambda i: trick[i].rank.value,
        )
        return playerPositions[winnerPos]


if __name__ == "__main__":
    players = [Player(i) for i in range(1, 5)]
    game = Game(players, Deck())
    game.dealAndSortHands()
    game.playTrickRounds()
