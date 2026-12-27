rooms = {
    "courtyard": {
        "name": "Temple Courtyard",
        "desc": "Oil lamps flicker around the stone courtyard. The priest waits by the empty pedestal. 'Find the Lunar Pearl before the eclipse and bring it back here,' he says.",
        "exits": {"north": "banyan", "east": "well", "west": "ghat"},
        "items": [],
    },
    "banyan": {
        "name": "Old Banyan",
        "desc": "Thick roots twist around a huge banyan tree. A locked iron gate blocks the path north.",
        "exits": {"south": "courtyard", "north": "sanctum"},
        "items": ["lamp"],
    },
    "well": {
        "name": "Stepwell",
        "desc": "Mossy stone steps lead down toward dark water. Something metal glints on a narrow ledge below.",
        "exits": {"west": "courtyard"},
        "items": ["key"],
    },
    "ghat": {
        "name": "River Ghat",
        "desc": "Cold river water rushes past the steps. A pitch-black tunnel cuts into the rock to the south.",
        "exits": {"east": "courtyard", "south": "tunnel"},
        "items": [],
    },
    "tunnel": {
        "name": "Dark Tunnel",
        "desc": "Your lamp lights up damp stone walls and puddles along the floor.",
        "exits": {"north": "ghat"},
        "items": ["rope"],
    },
    "sanctum": {
        "name": "Inner Sanctum",
        "desc": "The small shrine is completely silent. On a stone altar, the Lunar Pearl glows softly.",
        "exits": {"south": "banyan"},
        "items": ["pearl"],
    },
}


current_room = "courtyard"
inventory =[]
show_room = True

print("=== THE LUNAR PEARL ===")
print("Type 'go north' to move, or 'quit' to leave.")

while True:
    room = rooms[current_room]

    if show_room:
        print("\n---", room ["name"], "---")
        print(room["desc"])
        if room["items"]:
            print("You see:", ", ".join(room["items"]))
        print("Exits:", ", ".join(room["exits"].keys()))
        show_room= False

    cmd = input ("\n>").strip().lower()

    if cmd == "":
        continue
    elif cmd == "quit":
        print("You walk away from the temple. Goodbye!")
        break
    elif cmd == "go":
        print("Go where? Example: go north")
    elif cmd.startswith("go "):
        direction = cmd[3:].strip()
        if direction in room["exits"]:
            next_room = room["exits"][direction]

            if next_room == "sanctum" and "key" not in inventory:
                print("The iron gate to the sanctum is locked. You need a key.")
                continue

            if next_room == "tunnel" and "lamp" not in inventory:
                print("\nYou step into the pitch-black tunnel and slip on wet stone.")
                print("You fall into the underground drop. GAME OVER.")
                break

            current_room = next_room
            show_room = True
        else:
            print("You can't go that way.")

    elif cmd == "take":
        print("Take what? Example: take lamp")
    elif cmd.startswith("take "):
        item = cmd[5:].strip()
        if item in room["items"]:
            if item == "key" and "rope" not in inventory:
                print("The key is too far down the stepwell. You need a rope to reach it.")
                continue
            room["items"].remove(item)
            inventory.append(item)
            print(f"You picked up the {item}.")
        else:
            print(f"There is no {item} here.")
    elif cmd == "inv" or cmd == "inventory":
        if len(inventory) == 0:
            print("You aren't carrying anything.")
        else:
            print("Inventory:", ", ".join(inventory))
    elif cmd == "look":
        show_room = True
        
    else:
        print("I didn't get that. Try 'go north' or 'quit'.")