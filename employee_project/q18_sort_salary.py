from data.practice import more_detail

sorted_employee = sorted(
    more_detail["employees"],
    key=lambda x: x["salary"]
)

for emp in sorted_employee:

    print(emp["name"], emp["salary"])