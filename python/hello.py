# 1.Write a program that takes a number as input and prints whether it is positive, negative, or zero using if...elif...else.
# num = int(input("Enter num: "))
# if num>0:
#     print("num is pose")
# elif num<0:
#     print("num is nege")
# else:
#     print("zero number")
    
    
    
    
# 2.Write a program using a for loop to print all even numbers between 1 and 50

# for i in range(1, 50):
#     if i%2==0:
#         print(i)




# 3.Write a program using a while loop that keeps asking the user to enter a password until they enter the correct one.
# correct_password = "123456"
# password = ""
# while password != correct_password:
#     password = input("Enter password: ")
# print("correct_password")







# 4. Write a program that prints numbers from 1 to 20 but skips multiples of 3, using continue.
# for i in range(1, 20):
#     if i%3==0:
#         continue
#     print(i)
    
    
    
    
# 5. Write a program that searches for a specific number in a list using a for loop and break, printing "Found" if located and using the loop's else clause to print "Not found" otherwise. 

# numbers = [10,20,30,40,50]
# search = int(input("Enter num search: "))

# for num in numbers:
#     if num == search:
#         print("Found")
#         break
# else:
#     print("Not found")
    
    
    
    
# 6.Write a nested loop program that prints a multiplication table from 1 to 5.
# for i in range(1, 6):
#     for j in range(1, 6):
#         print(f"{i} x {j} = {i*j}")






# s = "aabcccccaaa"
# i=0
# j=0

# while i<len(s):
#     if s[i]==s[j]:
#         j+=1
#     else:
#         print(s[i]+str(j-i), end="")
#         i=j
        





print(bool([]))
print(bool([0])) 
print(bool("")) 
print(bool("False"))  





print(True + True + False + True)






learning_rate=0.01

if 0.0001 <= learning_rate <= 0.1:
    print("Valid learning rate")
else:
    print("Invalid learning rate")
    
    
    
    
print(not not True)  






a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)  
print(a is b)  




batch_size=0
batch_size=batch_size or 32
print(batch_size)  





predictions = []
if not predictions:
 print("No predictions")




temperature = 1.5
if 0 < temperature < 2:
 print("Valid temperature")
 
 
 
 
print(0 == False)
print(0 is False) 






import torch
use_gpu = True
if use_gpu and torch.cuda.is_available():
    print("Training on GPU")
else:
    print("Falling back to CPU")
    
    


