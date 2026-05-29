import datetime
from zoneinfo import ZoneInfo
from zoneinfo import available_timezones

# this gives us a local date and time with no timezone

dtoday = datetime.datetime.today()

# this gives us date and time but we pass time zone in .now()

dnow = datetime.datetime.now()

# this looks like it will give date time in utc but we need to install zoneifo package to get UTC
# dUTC = datetime.datetime.utcnow()

print(dtoday)
print(dnow)
# print(dUTC)

# if we have to aware the timezone we can use .now() , we need to instal tzdata so that we can use ZoneInfo

# dnow = datetime.datetime.now(ZoneInfo("UTC"))
# print(dnow)

# zones = available_timezones()

# for zone in sorted(zones):
#     print(zone)


dnow = datetime.datetime.now(ZoneInfo("Asia/Kolkata"))

print(dnow)
