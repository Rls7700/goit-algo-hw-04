import turtle

# Ф-я малює одну сторону кривої, використовує рекурсію, при 0 - пряма
def koch_curve(t: turtle.Turtle, length: float, level: int) -> None:

    if level == 0:
        t.forward(length)
    else:
        length /= 3

        koch_curve(t, length, level - 1)
        t.left(60)

        koch_curve(t, length, level - 1)
        t.right(120)

        koch_curve(t, length, level - 1)
        t.left(60)

        koch_curve(t, length, level - 1)

# Ф-я малює повну сніжинку Коха. складається з трьох кривих
def draw_koch_snowflake(level: int) -> None:

    screen = turtle.Screen()
    screen.title("Сніжинка Коха")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-250, 150)
    t.pendown()

    length = 500

    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)

    turtle.done()

# Основна фукнукція. Запитує рівень рекурсії.
def main() -> None:
    try:
        level = int(input("Введіть рівень рекурсії для сніжинки Коха: "))

        if level < 0:
            print("Рівень рекурсії не може бути відємними.")
            return
        
        draw_koch_snowflake(level)

    except ValueError:
        print("Помилка: потрібно ввести ціле число.")

if __name__ =="__main__":
    main()