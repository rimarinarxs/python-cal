def calculator():
    print("Калькулятор")
    print("Поддерживаемые действия калькулятора:")
    print("Арифметика: +, -, *, /, //, %, ")
    print("Сравнение: ==, !=, >, <, >=, <=")
    print("Логические: and, or, not")
    print("Побитовые: &, |, ^, ~, <<, >>")
    print("Принадлежность: in, not in")
    print("Тождественность: is, is not")
    print("---------------------------------")

    while True: 
        try:
            a = input("Введите первое значение: ")
            b = input("Введите второе значение: ")
            op = input("Введите нужное действие: ").strip()

            try:
                a_eval = eval(a)
            except:
                a_eval = a
            try:
                b_eval = eval(b)
            except:
                b_eval = b if b != "" else None

            result = None

          
            if op == "+":
                result = a_eval + b_eval
            elif op == "-":
                result = a_eval - b_eval
            elif op == "*":
                result = a_eval * b_eval
            elif op == "/":
                result = a_eval / b_eval
            elif op == "//":
                result = a_eval // b_eval
            elif op == "%":
                result = a_eval % b_eval
            elif op == "":
                result = a_eval ** b_eval

            
            elif op == "==":
                result = a_eval == b_eval
            elif op == "!=":
                result = a_eval != b_eval
            elif op == ">":
                result = a_eval > b_eval
            elif op == "<":
                result = a_eval < b_eval
            elif op == ">=":
                result = a_eval >= b_eval
            elif op == "<=":
                result = a_eval <= b_eval

          
            elif op == "and":
                result = bool(a_eval) and bool(b_eval)
            elif op == "or":
                result = bool(a_eval) or bool(b_eval)
            elif op == "not":
                result = not bool(a_eval)

           
            elif op == "&":
                result = int(a_eval) & int(b_eval)
            elif op == "|":
                result = int(a_eval) | int(b_eval)
            elif op == "^":
                result = int(a_eval) ^ int(b_eval)
            elif op == "~":
                result = ~int(a_eval)
            elif op == "<<":
                result = int(a_eval) << int(b_eval)
            elif op == ">>":
                result = int(a_eval) >> int(b_eval)

          
            elif op == "in":
                result = a_eval in b_eval
            elif op == "not in":
                result = a_eval not in b_eval

    
            elif op == "is":
                result = a_eval is b_eval
            elif op == "is not":
                result = a_eval is not b_eval

            else:
                print("Ошибка: неизвестный оператор!")
                continue  
            print(f"Результат: {result}")

        except ZeroDivisionError:
            print("Ошибка: деление на ноль!")
        except Exception as e:
            print(f"Произошла ошибка: {e}")

        
        again = input("Хотите продолжить? (да/нет): ").strip().lower()
        if again not in ("да", "yes", "y", "д"):
            print("Работа калькулятора завершена.")
            break
calculator()