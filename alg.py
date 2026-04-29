# FACTORIALS
def alg(n):
    fact=1
    for i in range(2,n+1):
        fact*=i
    print(fact)
alg(6)


# FIND THE BIGGEST NUMBER
def big_num():
    lis =[1,10,100,1000,10000,100000,1000000]
    biggest=lis[0]
    for num in lis:
        if num > biggest:
            biggest=num
            
    print(biggest)


# FIND THE SMALLERS NUMBER
def small_num():
    lis =[1,10,100,1000,10000,100000,1000000]
    smallest=lis[0]
    for num in lis:
        if num < biggest:
            smallest=num
            
    print(smallest)


