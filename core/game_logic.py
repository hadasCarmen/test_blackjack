from core.deck import *
from core.player_io import *
def calculate_hand_value(hand: list[dict]) -> int:
    dict_ranks={"A":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":10,"Q":10,"K":10}
    value_hand1=0
    value_hand2=0
    get_ace=False
    for card in hand:
        if not get_ace:
            if dict_ranks[card["rank"]]!= 1:
                value_hand1+=dict_ranks[card["rank"]]
                value_hand2+=dict_ranks[card["rank"]]
            else:
                get_ace=True
                value_hand1+=1
                value_hand2+=11
        else:
            value_hand1+=dict_ranks[card["rank"]]
            value_hand2+=dict_ranks[card["rank"]]
    if value_hand2<=21 and value_hand2>value_hand1:
        value_hand1=value_hand2
    return value_hand1

def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    player["hand"].append(deck.pop())
    player["hand"].append(deck.pop())
    dealer["hand"].append(deck.pop())
    dealer["hand"].append(deck.pop())
    print("player srart with:",calculate_hand_value(player["hand"]))
    print("dealer srart with:",calculate_hand_value(dealer["hand"]))
    return

def dealer_play(deck: list[dict], dealer: dict) -> bool:
    while calculate_hand_value(dealer["hand"])<17:
        dealer["hand"].append(deck.pop())
    if calculate_hand_value(dealer["hand"])>21:
        print("dealer invalid and lose")
        return False
    return True

def player_play(deck: list[dict], player: dict) -> bool:
    card=deck.pop()
    player["hand"].append(card)
    return card

def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
    deal_two_each(deck,player,dealer)
    choose=ask_player_action()
    while choose=="H":
        player_play(deck,player)
        if calculate_hand_value(player["hand"])>21:
            print("player invalid and lose")
            return
        choose=ask_player_action()
    if not dealer_play(deck,dealer):
        return
    value_hand_dealer=calculate_hand_value(dealer["hand"])
    value_hand_player=calculate_hand_value(player["hand"])
    if value_hand_dealer>value_hand_player:
        print("dealer win with: ",value_hand_dealer,"player lose with: ",value_hand_player)

        return
    elif value_hand_dealer<value_hand_player:
        print("dealer lose with: ",value_hand_dealer,"player win with: ",value_hand_player)
        return
    print("tie.")
    print("dealer with: ",value_hand_dealer,"player with: ",value_hand_player)
    return



    
