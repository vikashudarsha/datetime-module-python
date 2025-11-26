import datetime 
# today = datetime.datetime.now()

# print(today)

# output is:
# 2025-11-26 05:24:57.876739

# today = datetime.datetime.today()

# print(today)

# output is:
# 2025-11-26 05:26:23.395130

# today = datetime.datetime.today()

# print(today.month)

# output is:
# 11

# today = datetime.datetime.today()

# print(today.day)

# output is 
# 26

# today = datetime.datetime.today()

# print(today.hour)

# output is 
# 5

# Custome date time create/ want date

# datetime1 = datetime.datetime(2025,9,1,17,30,30)
# datetime2 = datetime.datetime(2025,9,2,5,30,30)

# print(datetime1)
# print(datetime2)


# output is 
# 2025-09-01 17:30:30
# 2025-09-02 05:30:30

# Difference eka balana vidiya

# print(datetime2-datetime1)

# output is :
# 12:00:00

# date1 = datetime.date(2024,5,4)
# date2 = datetime.date(2024,6,1)

# print(date2-date1)

# Output is :
# 28 days



# Custome  time create/ want time

# time1 = datetime.time(6,30,15)
# print(time1)

# Output is :
# 06:30:15

# Combine karana akaraya

# time1 = datetime.time(6,30,15)
# date1 = datetime.date(2024,6,1)
# datetime1 = datetime.datetime.combine(date1, time1)

# print(datetime1)

# Output is :
# 2024-06-01 06:30:15

#2024-06-01 me date ekata passe  davas 200k danaganna vidhiya

time1 = datetime.time(6,30,15)
date1 = datetime.date(2024,6,1)
datetime1 = datetime.datetime.combine(date1, time1)

timedelta1= datetime.timedelta(days=200)

new_datetime1 = datetime1+ timedelta1
print(new_datetime1)

# output is :
# 2024-12-18 06:30:15