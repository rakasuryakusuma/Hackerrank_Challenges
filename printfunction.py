def print_num(num):
    ans = ' '
    for i in range(1, num+1):
        ans = ans + str(i)

if __name__ == '__main__':
    n = int(input())
    print_num(n)