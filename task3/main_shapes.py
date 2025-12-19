from shapes import Square, Rectangle, Triangle, Circle


def demonstrate_shapes():
    """Демонстрация работы с фигурами."""
    
    # Создаем фигуры
    square = Square(5)
    rectangle = Rectangle(4, 6)
    triangle = Triangle(3, 4, 5)
    circle = Circle(3)
    
    shapes = [square, rectangle, triangle, circle]
    
    # Выводим информацию о фигурах
    print("=== Информация о фигурах ===")
    for shape in shapes:
        print(shape)
    
    # Сравниваем площади
    print("\n=== Сравнение площадей ===")
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            shape1, shape2 = shapes[i], shapes[j]
            if shape1.area_greater_than(shape2):
                print(f"{shape1.__class__.__name__} > {shape2.__class__.__name__} по площади")
            else:
                print(f"{shape1.__class__.__name__} < {shape2.__class__.__name__} по площади")
    
    # Сравниваем периметры
    print("\n=== Сравнение периметров ===")
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            shape1, shape2 = shapes[i], shapes[j]
            if shape1.perimeter_greater_than(shape2):
                print(f"{shape1.__class__.__name__} > {shape2.__class__.__name__} по периметру")
            else:
                print(f"{shape1.__class__.__name__} < {shape2.__class__.__name__} по периметру")


if __name__ == "__main__":
    demonstrate_shapes()