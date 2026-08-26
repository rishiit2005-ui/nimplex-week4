fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 3, 2, 1}  
print(numbers) 


fruits.add("grape")          
fruits.update(["mango", "kiwi","Watermelon"]) 
fruits.remove("banana")       
     

print(fruits.discard("pear"))
print(fruits.pop())
print(fruits)
print("Watermelon"in fruits)
print(len(fruits))


set1 = {1, 2, 3,5,6}
set2 = {4, 4, 5}
print(set1 & set2)           
print(set1 | set2)           
print(set2 - set1)            # Symmetric difference: {1, 2, 4, 5}