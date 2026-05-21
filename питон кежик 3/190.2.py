import datetime
now = datetime.datetime.now()
res = now.strftime('%H:%M:%S %Y/%m/%d:%w')

print(res)