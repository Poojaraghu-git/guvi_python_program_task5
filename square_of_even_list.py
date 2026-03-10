#craete a list
numbers = [ 2,3,4,5,6]
print("The actual list is: " , numbers)

#find the even list using lambda function
even = list(filter(lambda num: num%2==0 , numbers))
even_list = (list(even))
print("The even list is: " ,even_list)

#do square of the even_list
square = list(map(lambda num: num*num , even_list))
print("The square of even list is: " ,list(square))
