from data.practice import more_detail

youngest = max(emp["dob"] for emp in more_detail["employees"])

for emp in more_detail["employees"]:

    if emp["dob"] == youngest:
        print(emp["name"])