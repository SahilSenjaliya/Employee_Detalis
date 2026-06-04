from data.practice import more_detail
count = 0
for emp in more_detail["employees"]:
    if emp["department_id"] == 1:
        count += 1

print("HR Employees:", count)