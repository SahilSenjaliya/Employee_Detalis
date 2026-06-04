from data.practice import more_detail

count = 0

for emp in more_detail["employees"]:

    if emp["marital_status"] == "yes":

        print(emp)

        count += 1

print("Total Married Employees:", count)