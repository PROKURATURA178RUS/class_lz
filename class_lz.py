import matplotlib.pyplot as plt # Импорт библиотек, необходимых для построения графика
import numpy as np
import math


class Octagon:
    def __init__(self,side,angle,k1,k2,k3):
            # Переменная и константы
            self.side = side            
            self.angle = angle      
            self.k1 = k1 
            self.k2 = k2
            self.k3 = k3
    
# Функция, которая ищет радиус и площадь окружности, вписанной в восьмиугольник
    def inscribed_radius_square(self):  
        return((f'{(self.side / 2) * self.k1}; {3.14 * ((self.side / 2) * self.k1)**2}'))
        

# Функция, которая ищет радиус и площадь окружности, описанной около восьмиугольника
    def circumscribed_radius_square(self):  
        return((f'{(self.side / 2) * self.k2}; {((((self.side)**2) * 3.14) / 2) * self.k3}'))
        
       
# Функция, которая ищет площадь и периметр восьмиугольника
    def square_perimeter(self): 
        return((f'{2*((self.side)**2)*self.k1}; {self.side * 8}'))
        

# Функция, которая отрисует восьмиугольник и его вписанную и описанную окружности
    def draw(self): 
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.set_aspect('equal')

        R_out = self.side/ (2 * math.sin(math.pi / 8))  
        R_in = self.side/(2 * math.tan(math.pi / 8))
        
        x = [R_out * math.cos(i * np.pi/4) for i in range(8)]
        y = [R_out * math.sin(i * np.pi/4) for i in range(8)]
        
        ax.fill(x, y, color='green', label='Octagone')

# Окружность вписанная
        r_in = (self.side / 2) * self.k1
        circle_in = plt.Circle((0,0), r_in, color="red", fill=False, label="Inscribed cicrle")
        ax.add_patch(circle_in)

# Окружность описанная
        r_circ = ((self.side / 2) * self.k2)
        circle_circ = plt.Circle((0,0), r_circ, color="blue", fill=False, label="Circumscribed circle")
        ax.add_patch(circle_circ)

        plt.legend()
        plt.grid()
        plt.show()
   

        def __del__(self):
            print(f'Octagone has been succesfully deleted')