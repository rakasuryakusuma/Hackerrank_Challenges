n,m = list(map(int, input().split()))
my_arr = list(map(int, input().split()))
set_a = list(map(int, input().split()))
set_b = list(map(int, input().split()))

def happy_calc(n,m,my_arr, set_a, set_b):
    happiness = 0
    for num in my_arr:
        if num in set_a:
            happiness += 1
        elif num in set_b:
            happiness -= 1
    return happiness

print(happy_calc(n,m,my_arr,set_a,set_b))