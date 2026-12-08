#Method: Using the transfer function for simulation
import matplotlib.pyplot as plt
import numpy as np
import control as ct

plt.rcParams.update({"figure.figsize": (8, 4), "axes.grid": True})
ct.config.defaults["freqplot.dB"] = True

r, l, c = 2.0, 1.0, 0.5 #Ohm for resistor (r), henry for inductor (l) and faarad for capacitor (c)

s = ct.tf('s') #tf is a function that creates a transfer function and s is te laplace variable 
rlc_tf = s/(l*s**2 + r*s + 1/c)  #this creates the transfer function

result = ct.step_response(rlc_tf, T=np.linspace(0, 10, 1000))
plt.plot(result.time, result.outputs)
plt.xlabel("Time (s)")
plt.ylabel("Current i (A)")
plt.title("RLC circuit: current after a 1V step")
plt.show()

