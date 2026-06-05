import sys


def ask_choice(prompt, options):
    while True:
        print(prompt)
        for idx, option in enumerate(options, start=1):
            print(f"  {idx}. {option}")
        choice = input("Choose a number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return int(choice)
        print("Invalid choice. Please enter a valid number.\n")


def adventure():
    print("Welcome to the Forest of Whispering Paths!")
    print("Your mission: find the hidden treasure and escape the enchanted woods alive.\n")

    choice = ask_choice(
        "You stand before three paths in the forest. Which way do you go?",
        ["Follow the glowing moss toward the left.", "Take the wide path through the trees.", "Head toward the distant sound of water."]
    )

    if choice == 1:
        print("\nThe moss lights your way, but strange whispers follow you.")
        choice = ask_choice(
            "A mysterious figure appears. What do you do?",
            ["Talk to the figure.", "Ignore and keep walking.", "Run back the way you came."]
        )
        if choice == 1:
            print("\nThe figure reveals itself as the forest spirit. It gifts you a silver key.")
            treasure_path()
        elif choice == 2:
            print("\nYou move past the figure and find a hidden gate. The gate is locked.")
            lost_path()
        else:
            print("\nYou return to the entrance but the paths have shifted. You're lost.")
            lost_path()

    elif choice == 2:
        print("\nThe trees close in, and you hear the flapping of wings overhead.")
        choice = ask_choice(
            "A crow lands nearby and drops something shiny. What do you do?",
            ["Pick up the shiny item.", "Follow the crow.", "Ignore it and continue."]
        )
        if choice == 1:
            print("\nIt is a compass! You now know the direction of the hidden treasure.")
            treasure_path()
        elif choice == 2:
            print("\nThe crow leads you into a clearing with a sleeping beast. You quietly back away.")
            safe_path()
        else:
            print("\nYou keep walking, but the path narrows and you become disoriented.")
            lost_path()

    else:
        print("\nThe sound of water grows louder as you step into a misty riverbank.")
        choice = ask_choice(
            "A wooden boat is tied nearby. What do you do?",
            ["Use the boat to cross the river.", "Search the riverbank for clues.", "Turn away and choose a different path."]
        )
        if choice == 1:
            print("\nThe boat carries you to a hidden waterfall cavern.")
            treasure_path()
        elif choice == 2:
            print("\nYou find an old map piece pointing to a nearby tree stump.")
            treasure_path()
        else:
            print("\nYou wander back into the forest, and the mist covers your trail.")
            lost_path()


def treasure_path():
    print("\nYou arrive at a clearing with an ancient stone altar.")
    choice = ask_choice(
        "A glowing chest rests on the altar. How do you open it?",
        ["Use the silver key.", "Try to pry it open with a branch.", "Speak a magic word you invented."]
    )
    if choice == 1:
        print("\nThe chest opens cleanly. Inside is the hidden treasure and a map back home.")
        print("Congratulations! You found the treasure and escaped the Forest of Whispering Paths.\n")
    elif choice == 2:
        print("\nThe chest resists your efforts and the branch breaks. Suddenly, vines wrap around you.")
        print("You struggle but the forest keeps you. The treasure remains hidden.\n")
    else:
        print("\nYour words echo, but the chest does not respond. The forest remains silent.")
        print("You leave the chest behind and return to the forest, still searching.\n")


def safe_path():
    print("\nYou slip past danger and discover a covered trail leading to a stone door.")
    choice = ask_choice(
        "The door has a carved riddle: 'I am always hungry, I must always be fed.' What do you do?",
        ["Answer 'fire' to the riddle.", "Try to force open the door.", "Look for another path."]
    )
    if choice == 1:
        print("\nThe door opens with a rumble. Inside you find the treasure and a safe exit.")
        print("Well played! You solved the riddle and completed your adventure.\n")
    elif choice == 2:
        print("\nThe door won't budge, and the ground trembles beneath you.")
        print("You retreat before you are trapped, but the treasure remains beyond reach.\n")
    else:
        print("\nA hidden tunnel appears nearby, but it leads deeper into the woods.")
        print("Your adventure continues another day.\n")


def lost_path():
    print("\nThe woods pull you off course, and you stumble into a thorny thicket.")
    choice = ask_choice(
        "A faint trail appears. What is your next move?",
        ["Follow the faint trail.", "Climb a tree to look around.", "Sit and wait for help."]
    )
    if choice == 1:
        print("\nThe trail leads you back to the forest entrance. You're safe for now.")
        print("Maybe next time you'll find the treasure.\n")
    elif choice == 2:
        print("\nFrom the tree, you spot the glow of the meadow and safely climb down toward it.")
        treasure_path()
    else:
        print("\nNo one comes. Night falls, and the forest grows colder.")
        print("You decide to rest and try again in the morning.\n")


def main():
    adventure()
    while True:
        choice = ask_choice(
            "Would you like to play again?",
            ["Yes, again!", "Not right now."]
        )
        if choice == 1:
            print("\nRestarting your adventure...\n")
            adventure()
        else:
            print("\nThanks for playing! Come back anytime for another adventure.")
            sys.exit(0)


if __name__ == "__main__":
    main()
