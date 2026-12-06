"""Расчёты для варианта 7. Запуск: python ellipse.py"""

from math import cos, pi, sin, sqrt


CX, CY = 2, 1
A, B = 3, 2
C = sqrt(A * A - B * B)
E0 = C / A
STEPS = 4096
REQUIRED_CLEARANCE = 1.5
E_LIMIT = sqrt(1 - (REQUIRED_CLEARANCE / A) ** 2)


def minor_axis(e):
    """Малая полуось для фиксированной большой полуоси A."""
    return A * sqrt(1 - e * e)


def ellipse_point(t, b):
    return CX + A * cos(t), CY + b * sin(t)


def distance(p, q):
    dx, dy = p[0] - q[0], p[1] - q[1]
    return sqrt(dx * dx + dy * dy)


def quarter_length(b, steps=STEPS):
    """Сумма длин хорд на верхней правой четверти."""
    previous = ellipse_point(0, b)
    length = 0.0
    for i in range(1, steps + 1):
        point = ellipse_point(i * pi / (2 * steps), b)
        length += distance(previous, point)
        previous = point
    return length


def axis_intersections():
    dx = A * sqrt(1 - (CY / B) ** 2)
    dy = B * sqrt(1 - (CX / A) ** 2)
    return [(CX - dx, 0), (CX + dx, 0), (0, CY - dy), (0, CY + dy)]


def original_equation(point):
    x, y = point
    return 4 * x * x + 9 * y * y - 16 * x - 18 * y - 11


def verify():
    f1, f2 = (CX - C, CY), (CX + C, CY)
    equation_error = 0.0
    focus_error = 0.0
    for i in range(361):
        point = ellipse_point(i * pi / 180, B)
        equation_error = max(equation_error, abs(original_equation(point)))
        focus_sum = distance(point, f1) + distance(point, f2)
        focus_error = max(focus_error, abs(focus_sum - 2 * A))
    axes_error = max(abs(original_equation(p)) for p in axis_intersections())
    assert max(equation_error, focus_error, axes_error) < 1e-10
    return equation_error, focus_error, axes_error


def print_results():
    print(f"Центр ({CX}, {CY}), a = {A}, b = {B}, c = {C:.6f}, e = {E0:.6f}")
    print(f"Фокусы ({CX-C:.6f}, {CY}) и ({CX+C:.6f}, {CY})")
    for x, y in axis_intersections():
        print(f"Пересечение с осью ({x:.6f}, {y:.6f})")
    print("\n       e        b     Дуга    Обход   R в вершине")
    for e in (0, 0.1, 0.5, E0, E_LIMIT, 0.9):
        b = minor_axis(e)
        length = quarter_length(b)
        print(f"{e:8.6f} {b:8.5f} {length:8.5f} {4*length:8.5f} {b*b/A:10.5f}")
    print("\nСходимость на наиболее вытянутом эллипсе эксперимента (e = 0.9)")
    for steps in (16, 64, 256, 1024, 4096):
        print(f"N = {steps:4d}, длина = {quarter_length(minor_axis(0.9), steps):.9f}")
    eq_error, focus_error, axes_error = verify()
    print(f"Макс. невязка уравнения на 361 точке: {eq_error:.2e}")
    print(f"Макс. ошибка суммы фокусных расстояний: {focus_error:.2e}")
    print(f"Макс. невязка в пересечениях с осями: {axes_error:.2e}")


if __name__ == "__main__":
    print_results()
