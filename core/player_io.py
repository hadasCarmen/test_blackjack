def ask_player_action() -> str:
    choose=input("choose H to hit and S to stand.")
    while choose!="H" and choose!="S":
        choose=input("choose H to hit and S to stand. in large char")
    return choose


