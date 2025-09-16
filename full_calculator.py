print("1. Арифметические операторы")
print("2. Операторы сравнения")
print("3. Логические операторы")
print("4. Побитовые операторы")
print("5. Операторы принадлежности")
print("6. Операторы тождественности")
print("7. Выход")

while True:
    
    try:
        choice = int(input('\nВведите номер типа операций: '))
        
        if choice == 1:
            print("1) Сложение")
            print("2) Вычитание")
            print("3) Умножение")
            print("4) Деление")
            print("5) Целочисленное деление")
            print("6) Остаток от деления")
            print("7) Возведение в степень")
            
            op = int(input('\nВыберите операцию: '))
            
            if op == 1:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a + b
                print(result)
                
            elif op == 2:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a - b
                print(result)
                
            elif op == 3:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a * b
                print(result)
                
            elif op == 4:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                if b == 0:
                    print('На 0 делить нельзя')
                else:
                    result = a / b
                    print(result)
                    
            elif op == 5:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                if b == 0:
                    print('На 0 делить нельзя')
                else:
                    result = a // b
                    print(result)
                    
            elif op == 6:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                if b == 0:
                    print('На 0 делить нельзя')
                else:
                    result = a % b
                    print(result)
                    
            elif op == 7:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a ** b
                print(result)
                
        elif choice == 2:
            print("1) Равно")
            print("2) Не равно")
            print("3) Больше")
            print("4) Меньше")
            print("5) Больше или равно")
            print("6) Меньше или равно")
            
            op = int(input('\nВыберите операцию: '))
            
            if op == 1:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a == b
                print(result)
                
            elif op == 2:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a != b
                print(result)
                
            elif op == 3:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a > b
                print(result)
                
            elif op == 4:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a < b
                print(result)
                
            elif op == 5:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a >= b
                print(result)
                
            elif op == 6:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a <= b
                print(result)
                
        elif choice == 3:
            print("1) Логическое И")
            print("2) Логическое ИЛИ")
            print("3) Логическое НЕ")
            
            op = int(input('\nВыберите операцию: '))
            
            if op == 1:
                a = input('Введите первое значение (True/False): ').lower()
                b = input('Введите второе значение (True/False): ').lower()
                a = a == 'true'
                b = b == 'true'
                result = a and b
                print(result)
                
            elif op == 2:
                a = input('Введите первое значение (True/False): ').lower()
                b = input('Введите второе значение (True/False): ').lower()
                a = a == 'true'
                b = b == 'true'
                result = a or b
                print(result)
                
            elif op == 3:
                a = input('Введите значение (True/False): ').lower()
                a = a == 'true'
                result = not a
                print(result)
                
        elif choice == 4:
            print("1) Побитовое И")
            print("2) Побитовое ИЛИ")
            print("3) Побитовое ИСКЛЮЧАЮЩЕЕ ИЛИ")
            print("4) Побитовое НЕ")
            print("5) Побитовый сдвиг влево")
            print("6) Побитовый сдвиг вправо")
            
            op = int(input('\nВыберите операцию: '))
            
            if op == 1:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a & b
                print(result)
                
            elif op == 2:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a | b
                print(result)
                
            elif op == 3:
                a = int(input('Введите первое число: '))
                b = int(input('Введите второе число: '))
                result = a ^ b
                print(result)
                
            elif op == 4:
                a = int(input('Введите число: '))
                result = ~a
                print(result)
                
            elif op == 5:
                a = int(input('Введите число: '))
                b = int(input('Введите количество сдвигов: '))
                result = a << b
                print(result)
                
            elif op == 6:
                a = int(input('Введите число: '))
                b = int(input('Введите количество сдвигов: '))
                result = a >> b
                print(result)
                
        elif choice == 5:
            print("1) Принадлежность")
            print("2) Не принадлежность")
            
            op = int(input('\nВыберите операцию: '))
            
            if op == 1:
                item = input('Введите элемент для поиска: ')
                collection = input('Введите коллекцию через запятую: ').split(',')
                collection = [x.strip() for x in collection]
                result = item in collection
                print(result)
                
            elif op == 2:
                item = input('Введите элемент для поиска: ')
                collection = input('Введите коллекцию через запятую: ').split(',')
                collection = [x.strip() for x in collection]
                result = item not in collection
                print(result)
                
        elif choice == 6:
            print("1) Тождественно")
            print("2) Не тождественно")
            
            op = int(input('\nВыберите операцию: '))
            
            if op == 1:
                a = input('Введите первое значение: ')
                b = input('Введите второе значение: ')
                result = a is b
                print(result)
                
            elif op == 2:
                a = input('Введите первое значение: ')
                b = input('Введите второе значение: ')
                result = a is not b
                print(result)
                
        elif choice == 7:
            break
            
        else:
            print("Неверный выбор")
            
    except ValueError:
        print('Произошла ошибка')
    except Exception as e:
        print(f'Произошла ошибка: {e}')
    
    input("\nНажмите Enter для продолжения...")
