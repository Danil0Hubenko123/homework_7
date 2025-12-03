import turtle

def koch_curve(t, length, level):
    if level == 0:
        # Базовий випадок рекурсії: просто малюємо пряму лінію
        t.forward(length)
    else:
        # Крок рекурсії: ділимо лінію на 4 частини і вставляємо "горбик"
        new_length = length / 3.0
        
        # 1. Перша третина
        koch_curve(t, new_length, level - 1)
        
        # 2. Поворот на 60 градусів ліворуч (вершина горбика)
        t.left(60)
        koch_curve(t, new_length, level - 1)
        
        # 3. Поворот на 120 градусів праворуч (основа горбика)
        t.right(120)
        koch_curve(t, new_length, level - 1)
        
        # 4. Поворот на 60 градусів ліворуч (завершення сегмента)
        t.left(60)
        koch_curve(t, new_length, level - 1)

def koch_snowflake(t, length, level):
    """
    Малює сніжинку Коха, викликаючи koch_curve тричі.

    :param t: Об'єкт черепашки (turtle).
    :param length: Довжина початкової сторони трикутника.
    :param level: Рівень рекурсії.
    """
    # Сніжинка Коха складається з трьох кривих Коха.
    for _ in range(3):
        koch_curve(t, length, level)
        # Повертаємося на 120 градусів праворуч для малювання наступної сторони
        t.right(120)

def main():
    # --- Ініціалізація налаштувань ---
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.title("Фрактал Сніжинка Коха (Koch Snowflake)")
    
    t = turtle.Turtle()
    t.speed("fastest")  # Максимальна швидкість малювання
    t.penup()
    
    # Позиціонування черепашки на початковій позиції 
    # (зміщення, щоб фрактал був по центру екрана)
    start_length = 400
    t.goto(-start_length / 2, start_length / (2 * 3**0.5)) # Розрахунок вершини рівностороннього трикутника
    t.pendown()
    
    # --- Отримання вводу від користувача ---
    
    while True:
        try:
            level_input = turtle.textinput(
                "Рівень Рекурсії", 
                "Введіть рівень рекурсії (наприклад, 1, 2, 3):"
            )
            if level_input is None:
                # Якщо користувач натиснув 'Cancel'
                print("Малювання скасовано.")
                turtle.bye()
                return
            
            level = int(level_input)
            if level < 0:
                print("Рівень рекурсії має бути невід'ємним числом.")
                continue
            
            # Рівень 4 і вище може бути дуже повільним і вимагати багато ресурсів
            if level > 5:
                if not turtle.textinput("Увага!", f"Рівень {level} може бути дуже повільним. Продовжити? (y/n)").lower().startswith('y'):
                    continue
            break
            
        except ValueError:
            print("Будь ласка, введіть ціле число.")
            
    # --- Запуск малювання ---
    t.hideturtle() # Приховуємо іконку черепашки
    
    # Малювання
    koch_snowflake(t, start_length, level)

    print(f"Малювання Сніжинки Коха, рівень {level}, завершено.")
    
    # Залишаємо вікно відкритим до кліку
    screen.mainloop()

if __name__ == "__main__":
    main()
    
    