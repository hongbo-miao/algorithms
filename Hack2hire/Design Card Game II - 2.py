# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6977f6c391e8f239329f44db/practice?questionId=6986df8bfedd959e9aa443d6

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

    def playCard(self, leadSuit=None):
        valid = [c for c in self.hand if c.suit == leadSuit] or self.hand
        card = random.choice(valid)
        self.hand.remove(card)
        return card


@dataclass
class Game:
    players: list
    deck: Deck
    scores: dict = field(init=False)  # NEW

    def __post_init__(self):  # NEW
        # scores depends on players (one entry per player id), so it can’t be a plain default value. A default is evaluated when the class is defined, before any players exist.
        # field(default_factory=...) also can’t help, because the factory takes no arguments and can’t see self.players.
        self.scores = {p.id: 0 for p in self.players}

    def dealAndSortHands(self):
        self.deck.shuffle()
        hands = self.deck.deal(len(self.players))
        for p, hand in zip(self.players, hands):
            p.hand = hand
            p.sortHand()
            print(f"Player {p.id}: {len(p.hand)} cards")
            print(f"Player {p.id}: {p.hand}")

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
            winnerId = self.players[starterIdx].id
            points = self.calculateTrickPoints(trick)  # NEW
            self.scores[winnerId] += points  # NEW
            print(f"Player {winnerId} wins the round")
            print(f"Round winner took {points} points")  # NEW

    def determineTrickWinner(self, playerPositions, trick):
        leadSuit = trick[0].suit
        winnerPos = max(
            (i for i in range(len(trick)) if trick[i].suit == leadSuit),
            key=lambda i: trick[i].rank.value,
        )
        return playerPositions[winnerPos]

    # NEW: 5 -> 5, 10 -> 10, K -> 10, everything else 0
    def calculateTrickPoints(self, trick):
        pointValues = {5: 5, 10: 10, 13: 10}
        return sum(pointValues.get(c.rank.value, 0) for c in trick)

    # NEW
    def scoreAndPrintResults(self):
        print("\nFinal Scores:")
        for p in self.players:
            print(f"Player {p.id}: {self.scores[p.id]}")

        maxScore = max(self.scores.values())
        for p in self.players:
            if self.scores[p.id] == maxScore:
                print(f"Player {p.id} has the highest points")


if __name__ == "__main__":
    players = [Player(i) for i in range(1, 5)]
    game = Game(players, Deck())
    game.dealAndSortHands()
    game.playTrickRounds()
    game.scoreAndPrintResults()
