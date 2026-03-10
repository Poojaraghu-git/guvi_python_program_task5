#importing reduce function
from functools import reduce

#create a list
number = [5,2,3,4]

#lambda function
product =reduce(lambda num1,num2: num1*num2 , number)
print("The product of all the numbers in the list is: " ,product)


