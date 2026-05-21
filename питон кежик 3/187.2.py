import datetime
dt1 = '01-12-2025 16:07:5'
dt2 = '31:12:2025 10:32:45'
start = datetime.datetime.strptime(dt1, '%d-%m-%Y %H:%M:%S')
end = datetime.datetime.strptime(dt2, '%d:%m:%Y %H:%M:%S')
res = end - start

print(res) 