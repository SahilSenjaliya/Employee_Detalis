from data.practice import more_detail

oldest = min(emp["dob"] for emp in more_detail["employees"])

for emp in more_detail["employees"]:

    if emp["dob"] == oldest:
        print(emp["name"])