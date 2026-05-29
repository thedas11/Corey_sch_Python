import datetime

d = datetime.date(2026,5,25)
# this creates any customize date
print(d)
#output : 2026-05-25

tday = datetime.date.today()

print(tday)


# timedelta = it checks the difference btw two days or two times

tdelta = datetime.timedelta(days=7)

tday2 = tday + tdelta

print(tday2)

# output: 2026-06-01
# in short, if we want date then we add today + timedelta
# day2 = day1 + tdelta
# timedelta = day1 + day2

# I want to calculate the timedelta for my bday from today

bday = datetime.date(2026,5,1)

till_bday = datetime.date.today() - bday

print(till_bday)

# output = 24 days, 0:00:00

# if want only the days

print(till_bday.days)


# ------------xxxxxxxxxxx---------

# lets see datetime.time
# this gives us customize time
t = datetime.time(16,32,21,10000)
print(t)

# -----------------

# if we want to see date and time all together we need to use datetime.datetime

dt = datetime.datetime(2026,5,25,23,13,22,100000)

print(dt)

# --------------xxxxxxxxxxxxxxxx-------

print('more on datetime')

# this gives us a local date and time with no timezone

dtoday = datetime.datetime.today()

# this gives us date and time but we pass time zone in .now()

dnow = datetime.datetime.now()

# this looks like it will give date time in utc but we need to install zoneifo package to get UTC
dUTC = datetime.datetime.utcnow()

print(dtoday)
print(dnow)
print(dUTC)