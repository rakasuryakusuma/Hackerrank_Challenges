def average(array):
    dh = set(array)
    avg_h = sum(dh) / len(dh)

    return round(avg_h, 2)

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)