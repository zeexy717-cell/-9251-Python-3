import random

lst = [1, 1, 1, 2, 2, 3, 3, 4, 5]

# Получаем уникальные значения через set(), затем делаем выборку
unique_lst = list(set(lst))
result = random.sample(unique_lst, 3)
print(result)