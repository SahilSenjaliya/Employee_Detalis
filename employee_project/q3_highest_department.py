from data.practice import more_detail

department = []

for emp in more_detail["employees"]:
    department.append(emp["department_id"])

max_count = 0

for dep in set(department):

    count = department.count(dep)

    if count > max_count:

        max_count = count
        highest_department = dep

print("Highest Department ID:", highest_department)
print("Total Employees:", max_count)