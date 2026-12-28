# Day 16 Exercises

from datetime import datetime, date, time

now = datetime.now()
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
second = now.second
timestamp = now.timestamp()

format = now.strftime('%m/%d/%Y, %H:%M:%S')
print('Current Date & Time:', format)

today = '5 December, 2019'
today_time = datetime.strptime(today, '%d %B, %Y')
print(today_time)

now = datetime(year, month, day, hour, minute, second)
new_year = datetime(2027, 1, 1, 0, 0, 0)
diff = new_year - now
print(diff)

then = datetime(1970, 1, 1, 0, 0, 0)
gap = now - then
print(gap)