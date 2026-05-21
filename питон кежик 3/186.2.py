import datetime
res = datetime.date.today()
day_num = res.weekday()
if day_num >= 5:
    print('Выходной день')
else:
    print('Рабочий день')