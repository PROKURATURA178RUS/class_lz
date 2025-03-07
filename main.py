from class_lz import Octagon    # Импортируем файл с классом

# Объект
side1 = float(input('Write octagons side length:'))
octagon = Octagon(side1,135,1+(2**(1/2)),(4+2*2**(1/2))**(1/2),2 + 2**(1/2))

# Вывод вычислений
print("Inscribed circle radius and square:", octagon.inscribed_radius_square())

print("Circumscribed circle radius and square:", octagon.circumscribed_radius_square())

print("Octagon square:", octagon.square_perimeter())


# График
octagon.draw()