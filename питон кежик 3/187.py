import datetime
dt1 = '13/10/2018 22:15:45'
dt2 = '15/11/2018 09:47:16'
fmt = '%d/%m/%Y %H:%M:%S'
time1 = datetime.datetime.strptime(dt1, fmt)
time2 = datetime.datetime.strptime(dt2, fmt)
res= time2 - time1

print(res)