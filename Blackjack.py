#!/usr/bin/env python3
import random

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["♠", "♥", "♦", "♣"]


def draw_card():
    """Return a random (rank, suit) tuple."""
    return random.choice(RANKS), random.choice(SUITS)


def main():
    print("Welcome to Blackjack!")
    print("Test draw:", [draw_card() for i in range(5)])


if __name__ == "__main__":
    main()