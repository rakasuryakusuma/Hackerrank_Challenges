from collections import Counter

num_of_shoes = int(input())
list_of_size = list(map(int, input().split()))

num_cust = int(input())
counter_shoes = Counter(list_of_size)

total = 0
for cust in range(num_cust):
    size, price = list(map(int, input().split()))
    if size in counter_shoes.keys():
        if counter_shoes[size] > 0:
            total = total + price
            counter_shoes[size] -= 1

print(total)