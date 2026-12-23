def nest_students(name_score):
    scores = []
    for student in name_score:
        scores.append(student[1])

    sorted_scores = sorted(set(scores))
    second_lowest = sorted_scores[1]

    name_second_lowest = []
    for student in name_score:
        if student[1] == second_lowest:
            name_second_lowest.append(student[0])
    name_second_lowest = sorted(name_second_lowest)

    for name in name_second_lowest:
        print(name)

if __name__ == '__main__':
    name_score = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        name_score.append([name, score])

    nest_students(name_score)