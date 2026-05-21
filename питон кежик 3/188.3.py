import datetime
import calendar
current_year = datetime.date.today().year
res = calendar.isleap(current_year)
print(f"Год {current_year} високосный? {res}")