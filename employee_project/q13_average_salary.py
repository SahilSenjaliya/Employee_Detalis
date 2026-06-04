from data.practice import more_detail

total_salary = 0

for emp in more_detail["employees"]:
    total_salary += emp["salary"]

average = total_salary / len(more_detail["employees"])

print("Average Salary:", average)