'''
Whene we use "Yhe data structure :list" in python 
we must write "[] and ,"
'''
best_friends = ["Lili", "Angela", "Laura", "Nini"]
print(best_friends[1])
contries = [ "Spain","France","Canada", "Germany",]
print(contries[0])
numbers = [1,4,5,8,55,77,45,37]
print(numbers[6])
'''
if our list is very long and we need print the last ithem in  it 
we write like this:
'''
print(numbers[-1])
# here we run "37"

print("The firt frind in my list is",best_friends[0] ,"and the last one is",best_friends[-1])
# Here we can use olso the "f string":
print(f"The firt frind in my list is {best_friends[0]} and the last one is {best_friends[-1]}")

# if i want print all the list :
print(best_friends)
print(contries)
print(numbers)

# If we want to change one of the list items before printing, we do the following:
contries[-3] = "Francia"
print(contries)