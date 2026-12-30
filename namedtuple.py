from collections import namedtuple

n = int(input())

fields = input().split()
total_marks = 0

for student in range(n):
    students = namedtuple('student', fields)
    MARKS, NAME, CLASS, ID = input().split()
    student = students(MARKS, CLASS, ID, NAME)
    total_marks += int(students.MARKS)
print('{:.2f}'.format(total_marks/n))