def person(**kwargs):
    name = kwargs.get('name', 'Гость')
    age = kwargs.get('age', 0)
    return name, age
print(person(name='Юля', age=17))  # ('Иван', 30)