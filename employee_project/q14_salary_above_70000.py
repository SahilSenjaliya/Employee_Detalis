from data.practice import more_detail

for emp in more_detail["employees"]:

    if emp["salary"] > 70000:
        print(emp["name"], emp["salary"])