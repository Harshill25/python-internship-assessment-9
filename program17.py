marks = {"Rahul": 85, "Amit": 90, "Raj": 78}

maximum = max(marks, key=marks.get)

print("Maximum marks:", maximum)