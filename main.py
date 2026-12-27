rooms = {
    "courtyard": {
        "name": "Temple Courtyard",
        "desc": "Oil lamps flicker around the stone courtyard. The priest waits by the empty pedestal. 'Find the Lunar Pearl before the eclipse and bring it back here,' he says",
        "exits": {"north": "banyan", "east":"well"},
    },
    "banyan": {
        "name": "Old Banyan",
        "desc": "Thick roots twist around a huge banyan tree. A heavy iron gate stands to the north.",
        "exits": {"south": "courtyard"},
    },
    "well": {
        "name": "Stepwell",
        "desc": "Mossy stone steps lead down toward dark water. Something metal glints far below.",
        "exits": {"west": "courtyard"},
    },
}

current_room = "courtyard"

print("=== THE LUNAR PEARL ===")
print("Type 'go north' to move, or 'quit' to leave.")

while True:
    room = rooms[current_room]
    print("\n---", room ["name"], "---")
    print(room["desc"])

    print("Exits:", ", ".join(room["exits"].keys()))

    cmd = input ("\n>").strip().lower()

    if cmd == "":
        continue
    elif cmd == "quit":
        print("You walk away from the temple. Goodbye!")
        break
    elif cmd. startswith("go"):
        direction = cmd[3:].strip()
        if direction in room["exits"]:
            current_room = room["exits"][direction]
        else:
            print("You can't go that way.")
    else:
        print("I didn't get that. Try 'go north' or 'quit'.")