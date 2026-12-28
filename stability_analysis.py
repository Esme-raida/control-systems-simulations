import numpy as np
import matplotlib.pyplot as plt
import control as ct

#STABLE SYSTEM
s = ct.tf('s')
G = (s + 2) / (s**3 + 4*s**2 + 6*s + 4)

print("Transfer Function of the Stable System:")
print(G)
print("Poles", ct.poles(G))
print("Zeros", ct.zeros(G))

ct.pole_zero_plot(G, title="Pole-Zero Plot of G(s) - Stable System")

plt.grid(True)
plt.show()


#UNSTABLE SYSTEM
#defining our transfer function  using just their coefficients - another way of defining it
numerator = [1, 2]
denominator = [1, -1, -2]

G_unstable = ct.TransferFunction(numerator, denominator) 

print("Transfer Function of the Unstable System:")
print(G_unstable)
print("Poles", ct.poles(G_unstable))
print("Zeros", ct.zeros(G_unstable))

ct.pole_zero_plot(G_unstable, title="Pole-Zero Plot of G(s) - Unstable System")

plt.grid(True)
plt.show()

