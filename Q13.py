from datetime import date
dob = date(2005,9,18)
target = date(2025,10,29)
years = target.year - dob.year - ((target.month, target.day) < (dob.month, dob.day))
print(years)
