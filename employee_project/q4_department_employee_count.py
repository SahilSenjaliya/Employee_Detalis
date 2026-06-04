from data.practice import data, more_detail

for dep in data["departments"]:

    count = 0

    for emp in more_detail["employees"]:

        if dep["id"] == emp["department_id"]:

            count += 1

    print(dep["name"], ":", count)