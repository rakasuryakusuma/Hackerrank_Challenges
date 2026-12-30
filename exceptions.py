items = int(input())

for i in range(items):
    a, b = input().split()
    try:
        ans = int(a) // int(b)
    except ZeroDivisionError as e:
        print("Error Code:", e)
    except ValueError as v:
        print("Error Code",v)