from colorama import Fore, Style, init
init(autoreset=True)

print(Fore.MAGENTA + r'''
               /\                 /\ 
              /  \   🦇     🦇   /  \     
             /    \             /    \ 
            /      \    🦇     /      \ 
''' + Fore.RED + r'''
              .-.                            .-.
     ______   |=|            ______        |=|
    /      \  |=|   ______  /      \       |=|
   |        | |=|  /      \|        |      |=|
   |  .--.  |_|_|_|  .--.  |  .--.  |   .--.|_|--.
   |  |  |   |     |  |  |  |  |  |  |   |  |     |
   |  |  |   |     |  |  |  |  |  |  |   |  |     |
   |  '--'   |     |  '--'  |  '--'  |   |  '--.  |
   |         |     |        |        |   |     |  |
   '--------- '---' --------'--------'   '-----'--'
''' + Fore.YELLOW + r'''
       \|/             HAUNTED HOUSE             \|/
        |       Enter... if you dare...           |
        ^                                        ^
''' + Fore.GREEN + r'''
             ⚰️      ⚰️         ☠️        ⚰️
''' + Style.RESET_ALL)
print("\033[1;32;40mWelcome to the Haunted House.\033[0m")
print("\033[1;31;40mYour mission is to escape alive.\033[0m\n")
First_choice= input("\033[1;32;40mEnter through front door or back door?\033[0m").lower()
if First_choice == "front":
    print("\033[1;34;40mcontinue\033[0m")
    second_choice= input("\033[1;32;40mGo upstairs or explore basement?\033[0m").lower()
    if second_choice == "upstairs":
        print("\033[1;34;40mcontinue\033[0m")
        third_choice= input("\033[1;32;40mWhich room? Library, Bedroom, or Kitchen\033[0m").lower()
        if third_choice == "library":
            print("\033[1;35;40mFound a secret passage. You Win!\033[0m")
        elif third_choice == "bedroom":
            print("\033[1;31;40mMonster under the bed. Game Over.\033[0m")
        elif third_choice == "kitchen":
            print("\033[1;31;40mPoisoned food. Game Over.\033[0m")
        else:
            print("\033[1;31;40mLost in the dark. Game Over.\033[0m")
    else:
        print("\033[1;31;40mGhost catches you. Game Over\033[0m")
else:
    print("\033[1;31;40mTrapdoor opens. Game Over\033[0m")
