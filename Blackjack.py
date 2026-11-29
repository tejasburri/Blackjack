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

def is_blackjack(hand):
    #natural blackjack is 21 with exactly two cards
    return len(hand) == 2 and hand_value(hand) == 21

def player_turn(player, dealer):
    #player hits or stands. returns True if the player busts
    while hand_value(player) < 21:#at 21 the player stands automatically
        choice = input("\n(H)it or (S)tand? ").strip().lower()
        if choice in ("h", "hit"):
            player.append(draw_card())
            show_table(player, dealer)
            if hand_value(player) > 21:
                print("\nYou busted!")
                return True
        elif choice in ("s", "stand"):
            break
        else:
            print("Please enter H or S.")
    return False

def dealer_turn(player, dealer):
    #dealer reveals the hidden card and hits until 17 or more
    print("\nDealer reveals the hidden card...")
    show_table(player, dealer, hide_dealer=False)
    while hand_value(dealer) < 17:
        dealer.append(draw_card())
        print("\nDealer hits.")
        show_table(player, dealer, hide_dealer=False)
    if hand_value(dealer) > 21:
        print("\nDealer busts!")
        return True
    return False

def play_round():
    player = [draw_card(), draw_card()]
    dealer = [draw_card(), draw_card()]
    show_table(player, dealer)
    if is_blackjack(player) or is_blackjack(dealer):
        print("\nBlackjack!")
        show_table(player, dealer, hide_dealer=False)
        return
    if player_turn(player, dealer):
        print("Dealer wins this round.")
        return
    print(f"\nYou stand on {hand_value(player)}.")
    dealer_turn(player, dealer)