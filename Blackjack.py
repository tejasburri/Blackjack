#!/usr/bin/env python3
import random

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["♠", "♥", "♦", "♣"]


def draw_card():
    #Return a random (rank, suit) tuple.
    return random.choice(RANKS), random.choice(SUITS)


def main():
    print("Welcome to Blackjack!")


if __name__ == "__main__":
    main()

def card_value(rank):
    #value of a single card
    if rank == "A":
        return 11
    if rank in ("J", "Q", "K"):
        return 10
    return int(rank)


def hand_value(hand):
    #total of a hand
    total = sum(card_value(rank) for rank, _ in hand)
    aces = sum(1 for rank, _ in hand if rank == "A")
    while total > 21 and aces:
        total -= 10#turn one ace from 11 into 1
        aces -= 1
    return total


