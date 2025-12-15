class One():
    a = 1
    b = 2

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def plus(self):
        print(f'---------------------------------------------------------')
        print(f'+ Сложение: {self.a} и {self.b} >>> {self.a + self.b}')

    def minus(self):
        print(f'- Вычитание: {self.a} и {self.b} >>> {self.a - self.b}')

    def mult(self):
        print(f'* Умножение: {self.a} и {self.b} >>> {self.a * self.b}')

    def dividing(self):
        print(f'% Деление: {self.a} и {self.b} >>> {self.a // self.b}')
        print(f'----------------------------------------------------------')


plus = One(3, 12)
plus.plus()
minus = One(4, 5)
minus.minus()
mult = One(6, 2)
mult.mult()
div = One(15, 3)
div.dividing()


class Student:
    def __init__(self, name, age, number):
        self.name = name
        self.age = age
        self.number = number
        self.group = 'Unknown'
    
    def name_stud(self):
        return self.name
    
    def age_stud(self):
        return self.age
    
    def id_stud(self):
        return self.number
    
    def change_age(self, ch_age):
        
        print(f'>>> Возраст {self.name} изменился с {self.age} на {ch_age}')

            
    def change_group(self, ch_group):
        print(f'>>> Группа {self.name} изменилась с {self.group} на {ch_group}')
        
    def show_list_stud(self):
        print('|||||||||||007')
        print(f'-- Имя : {self.name}')
        print(f'-- Возраст: {self.age}')
        print(f'-- Номер : {self.number}')
        print(f'-- Группа : {self.group}')
        print('*************************')
        
student1 = Student('James Bond', 30, '007')
student1.show_list_stud()
student1.change_age(21)
student1.change_group('MI-6')
        