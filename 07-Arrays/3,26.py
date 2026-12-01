import math
import matplotlib.pyplot as plt

x = []
y = []

# 1. Wrzucamy stopnie od 0 do 360
for n in range(0, 361):
    x = x + [n]

# 2. Dla każdego stopnia liczymy radian, potem sinus i wrzucamy do y
for n in x:
    rad = math.radians(n)
    sin_val = math.sin(rad)
    y = y + [sin_val]

plt.plot(x, y)
plt.show()