from data.practice import more_detail

count = 0

for emp in more_detail["employees"]:
    if emp["department_id"] == 3:
        count += 1

print("IT Employees:", count)