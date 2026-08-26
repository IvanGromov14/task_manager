import math
def counter():

    n = int(input())
    if n > 100000:
        exit()
    if n < 6:
        stop = 15
    else:
        stop = int(k * (math.log(k) + math.log(math.log(k)))) + 100
    valis = [True] * stop
    valis[0] = valis[1] = False
    prime = 0
    for i in range(2, stop):
        if valis[i]:
            prime += 1
            if prime == n:
                print(i)
                break
            for j in range(i * i, stop, i):
                valis[j] = False

counter()
