from data.practice import data, more_detail

for dep in data["departments"]:

    total_salary = 0

    for emp in more_detail["employees"]:

        if dep["id"] == emp["department_id"]:

            total_salary = emp["salary"] + total_salary

    print(dep["name"], ":", total_salary)