from data.practice import more_detail

salary_list = []

for emp in more_detail["employees"]:
    salary_list.append(emp["salary"])

max_salary = max(salary_list)


for emp in more_detail["employees"]:

    if emp["salary"] == max_salary:
        print(emp["name"], emp["salary"])