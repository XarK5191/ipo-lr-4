#Popov Ignat #Имя Фамилия
array = input("Введите числа через пробел: ") # просим ввести пользователя список
newarray = [int(i) for i in array.split()] # тут разбиваем полученные данные на отдельные символы в список
squarearray = [(i**2) for i in newarray] # тут перебираем список и каждый элемент возводим в квадрат
print(squarearray) # выводим список