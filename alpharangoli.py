def print_rangoli(size):
    alphabet = [chr(i) for i in range(97, 123)]
    alphabet = alphabet[:size]
    indices = list(range(size))
    indices = indices[:-1] + indices[::-1]
    for i in indices:
        start_idx = i + 1
        original = alphabet[-start_idx:]
        reverse = original[::-1]
        row = reverse + original[1:]
        width = size * 4 - 3
        row = row.center(width, '-')
        print(row)

if __name__ == '__main__':
    n = int(input())
    print_rangoli(n)