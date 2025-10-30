std_mark = {
    'jenny': 10,
    'harry': 78,
    'dimpy': 56,
    'rahul': 41,
    'prem': 88
}
std_grade = {}
for i in std_mark:
    mark = std_mark[i]
    if mark > 90:
        std_grade[i] = 'A+'
    elif mark > 80:
        std_grade[i] = 'A'
    elif mark > 70:
        std_grade[i] = 'B+'
    elif mark > 60:
        std_grade[i] = 'B'
    elif mark > 50:
        std_grade[i] = 'c+'
    else:
       std_grade[i] = 'failed'

print(std_grade)