def count_even(a):
    k = 0
    for x in a:
        if x % 2 == 0:
            k += 1
    return k

a = list(map(int, input().split()))
print(count_even(a))
