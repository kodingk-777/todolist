# todo_loop_minimal.py

todos = []

while True:
    print("\nMenu: add / list / remove / quit")
    cmd = input("> ")

    if cmd == "add":
        item = input("Add to-do: ")
        if item:                 # ignore empty Enter
            todos.append(item)
            print("Added.")
        else:
            print("Nothing added.")
    elif cmd == "list":
        print("To Do List:", todos)
    elif cmd == "remove":
        name = input("Remove which exact item? ")
        # remove will error if not found; that's okay for now
        try:
            todos.remove(name)
            print("Removed.")
        except ValueError:
            print("That item isn't on the list.")
    elif cmd == "quit":
        print("Final list:", todos)
        break
    else:
        print("Unknown command.")
