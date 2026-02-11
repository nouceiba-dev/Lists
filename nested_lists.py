# Nested lists is more then one list in one list 
basket = [["Apples", "bananas"],["Milk", "Water"]]
print(basket[0])
# here the result of print is '["Apples", "bananas"]' not ["Apples"]
# if i want to print 'Apples' only i make :
print(basket[0][0])
# if i want to print one item for the two lists in basket :
print(basket[0][0],basket[1][0])
# of i want to add items to my list:
dessert =["Cakes", "Candy"]
basket.append(dessert)
print(basket)
'''
The function(.append())   always adds the new item to the end of the list.
If we want to add the item but not to the end of the list, here we use the method:
"insert()".
'''
books = ["Book2", "Book3", "Book5"]
#If we want to add an element in its correct place, we write:
books.insert(0,"Book1")
books.insert(3,"Book4")
print(books)
# if i want to add "Book6" i can use two ways:
# 1st way :
books.append("Book6")
# 2nd way :
books.insert(5,"Book6")
