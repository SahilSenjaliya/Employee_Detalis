from data.practice import more_detail

salary = []

for emp in more_detail["employees"]:
    salary.append(emp["salary"])

minimum_salary = min(salary)

for emp in more_detail["employees"]:

    if emp["salary"] == minimum_salary:
        print(emp["name"], emp["salary"])