# We have this list:
list1 = [["Apples", "Bananas"],["Milk", "Water"]]
print(list1)
print(input("Press enter to change the content"))
list1[0].insert(0, "Oranges")
list1[0].append("Kiwi")
list1[1].insert(0, "Coffee")
list1[1].append ("Tea")
list1[1].remove("Water")
list1.append([1, 2, 3])
print(f"Here is the updated basket:\n {list1} ")