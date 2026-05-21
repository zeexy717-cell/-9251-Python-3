lst = ['User1', 'User2', 'user3', 'User4']
result = all(item[0].isupper() for item in lst)

print(result)
