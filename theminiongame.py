def minion_game(string):
    vowels = "AIUEO"
    length = len(string)

    kevin_scores = stuart_scores = 0

#  usually, substring that start from index i == the rest of letter from index i until the end of the string
    for i in range (length):
        if string[i] in vowels:
            kevin_scores += length - i
        else:
            stuart_scores += length - i

    if stuart_scores > kevin_scores:
        print(f"Stuart {stuart_scores}")
    elif kevin_scores > stuart_scores:
        print(f"Kevin {kevin_scores}")
    else:
        print("Draw")

if __name__ == '__main__':
    s = input()
    minion_game(s)