lst = ['a', 'b', ' ', 'c', '']
result = any(item.isspace() for item in lst)

print(result)