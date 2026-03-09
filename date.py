import datetime
print(datetime.date.today())
print(datetime.datetime.now())
print(datetime.datetime(2026,1,22))
print(datetime.timedelta(days=5))
today=datetime.date.today()
future_date=today+datetime.timedelta(days=4)
print(future_date)
