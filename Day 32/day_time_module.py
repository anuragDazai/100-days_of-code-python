import datetime as dt

now = dt.datetime.now() #  this returns a object of the current date and time, we created a instance of the datetime class
print(now)
print(now.year) # this is used to get the year
print(now.month) # this is used to get the month
print(now.day) # this is used to get the day
print(now.hour) # this is used to get the hour
print(now.minute) # this is used to get the minute
print(now.second) # this is used to get the second
print(now.microsecond) # this is used to get the microsecond
print(now.weekday()) # this returns a number that represents the day of the week starts from 0 to 6 where 0 is monday and 6 is sunday
print(now.strftime("%Y-%m-%d %H:%M:%S")) # this is used to format the date and time
# print(dt.datetime.weekday)


date_of_birth = dt.datetime(year=2000, month=1, day=1) # this is used to create a date object
print(date_of_birth)