#!/usr/bin/env python3
import random

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["♠", "♥", "♦", "♣"]


def draw_card():
    #Return a random (rank, suit) tuple.
    return random.choice(RANKS), random.choice(SUITS)


def main():
    print("Welcome to Blackjack!")
    play_round()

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

def format_card(card):
    rank, suit = card
    return f"{rank}{suit}"

def format_hand(hand):
    return " ".join(format_card(card) for card in hand)

def show_table(player, dealer, hide_dealer=True):
    #print both hands
    #dealers second card stays hidden
    print()
    if hide_dealer:
        print(f"Dealer: {format_card(dealer[0])} [??]")
    else:
        print(f"Dealer: {format_hand(dealer)}  (total: {hand_value(dealer)})")
    print(f"You:    {format_hand(player)}  (total: {hand_value(player)})")

def player_turn(player, dealer):
    #Let the player hit or stand.
    while True:
        choice = input("\n(H)it or (S)tand? ").strip().lower()
        if choice in ("h", "hit"):
            player.append(draw_card())
            show_table(player, dealer)
        elif choice in ("s", "stand"):
            break
        else:
            print("Please enter H or S.")

def play_round():
    player = [draw_card(), draw_card()]
    dealer = [draw_card(), draw_card()]
    show_table(player, dealer)
    player_turn(player, dealer)


