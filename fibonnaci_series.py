#create a function
def fibo(count):
    num1 = [0,1]
#create a condition for fibonnaci series
    any(map(lambda _:num1.append(sum(num1[-2:])),range(2,count)))

    return num1[:count]
print(fibo(20))
