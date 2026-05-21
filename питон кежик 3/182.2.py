lst = ['12', '13', '14', '15']
result = all(item.startswith('1') for item in lst)

print(result)