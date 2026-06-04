from data.practice import more_detail
from datetime import datetime

def find_age(dob):

    today = datetime.today()

    dob = datetime.strptime(dob, "%Y-%m-%d")

    age = today.year - dob.year

    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    return age

age_group = {
    "20-30": [],
    "30-40": [],
    "40-50": []
}

for emp in more_detail["employees"]:

    age = find_age(emp["dob"])

    if 20 <= age <= 30:
        age_group["20-30"].append(emp["name"])

    elif 30 <= age <= 40:
        age_group["30-40"].append(emp["name"])

    elif 40 <= age <= 50:
        age_group["40-50"].append(emp["name"])

print(age_group)