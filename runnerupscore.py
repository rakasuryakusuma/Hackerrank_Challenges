def runner_up(arr_students):
    arr_students = list(arr_students)
    arr_students.sort(reverse=True)
    for score in range(len(arr_students)):
        if arr_students[score] != arr_students[score+1]:
            break
        else:
            continue

    print(runner_up)    

if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())

    runner_up(n, arr)