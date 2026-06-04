from data.practice import more_detail

married = 0
unmarried = 0

for emp in more_detail["employees"]:

    if emp["marital_status"] == "yes":
        married += 1

    else:
        unmarried += 1

print("Married:", married)
print("Unmarried:", unmarried)