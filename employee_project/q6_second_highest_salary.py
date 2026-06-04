from data.practice import more_detail

salary = []

for emp in more_detail["employees"]:
    salary.append(emp["salary"])

unique_salary = sorted(set(salary), reverse=True)

second_highest = unique_salary[1]

for emp in more_detail["employees"]:

    if emp["salary"] == second_highest:
        print(emp["name"], emp["salary"])