from person import Student, GraduateStudent


def demonstrate_students():
    """Демонстрация работы со студентами и аспирантами."""
    
    # Создаем студентов и аспирантов
    student1 = Student("Иван", "Иванов", 20, "ГР-01", 5.0)
    student2 = Student("Петр", "Петров", 21, "ГР-02", 4.5)
    student3 = Student("Сидор", "Сидоров", 22, "ГР-03", 3.0)
    
    grad_student1 = GraduateStudent("Анна", "Смирнова", 25, "АСП-01", 5.0, 
                                    "Исследование алгоритмов машинного обучения")
    grad_student2 = GraduateStudent("Мария", "Кузнецова", 26, "АСП-02", 4.7,
                                    "Разработка квантовых вычислений")
    
    people = [student1, student2, student3, grad_student1, grad_student2]
    
    # Выводим информацию о всех
    print("=== Информация о студентах и аспирантах ===")
    for person in people:
        person.print_info()
        person.print_scholarship()
        print("-" * 40)
    
    # Сравниваем стипендии
    print("\n=== Сравнение стипендий ===")
    for i in range(len(people)):
        for j in range(i + 1, len(people)):
            p1, p2 = people[i], people[j]
            if p1.scholarship_greater_than(p2):
                print(f"{p1.full_name} > {p2.full_name} по стипендии")
            elif p1.scholarship_less_than(p2):
                print(f"{p1.full_name} < {p2.full_name} по стипендии")
            else:
                print(f"{p1.full_name} = {p2.full_name} по стипендии")


if __name__ == "__main__":
    demonstrate_students()