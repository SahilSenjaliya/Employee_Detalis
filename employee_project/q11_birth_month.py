from data.practice import more_detail
from datetime import datetime

month_data = {}

for emp in more_detail["employees"]:

    dob = datetime.strptime(emp["dob"], "%Y-%m-%d")

    month_name = dob.strftime("%B")

    if month_name not in month_data:
        month_data[month_name] = []

    month_data[month_name].append({
        "name": emp["name"],
        "dob": emp["dob"]
    })

print(month_data)