import random

def build_standard_deck() -> list[dict]:
    dict_ranks=["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
    suites=["H","C","D","S"]
    
    deck=[]
    for rank in dict_ranks:
        for suite in suites:
           card={}
           card["rank"]=rank
           card["suite"]=suite
           deck.append(card)
    return deck

def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for i in range(swaps):
        i=random.randint(0,51)
        j=random.randint(0,51)
        while True:
            if deck[i]["suite"]=="H":
                if i%5!=0:
                    i=j
            elif deck[i]["suite"]=="C":
                if j%3!=0:
                    j=i
            elif deck[i]["suite"]=="D":
                if j%2!=0:
                    j=i
            else:
                if j%7!=0:
                    j=i
            if i==j:
                i=random.randint(0,51)
                j=random.randint(0,51)
            break
        deck[i],deck[j]=deck[j],deck[i]

    return deck
