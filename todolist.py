to_do_list = []

item = input("Add to-do: ")
to_do_list.append(item)

print(to_do_list)

remove_item = input("Remove a to-do: ")
to_do_list.remove(remove_item)

print("Updated To Dos: ", to_do_list)