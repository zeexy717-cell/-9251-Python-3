txt = {
    'Lev': 'Lev@gmail.com',
    'Tigr': 'Tigr@mail.net',
    'Leopart': 'Leopart@mail.org'
}
txt= {name: email.lower() for name, email in txt.items()}

print(txt)