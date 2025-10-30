from core.game_logic import *
from core.deck import *
from core.player_io import *

if __name__ == "__main__":
    deck=build_standard_deck()
    deck=shuffle_by_suit(deck,swaps=5000)
    player={"hand":[]}
    dealer={"hand":[]}
    run_full_game(deck,player,dealer)