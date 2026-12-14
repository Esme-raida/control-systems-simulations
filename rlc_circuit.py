#Method: Using the transfer function for simulation
import matplotlib.pyplot as plt
import numpy as np
import control as ct

plt.rcParams.update({"figure.figsize": (8, 4), "axes.grid": True})
ct.config.defaults["freqplot.dB"] = True

r_values = [0.5, 2.0, 4.0]
l, c = 1.0, 0.5 #Ohm for resistor (r), henry for inductor (l) and faarad for capacitor (c)

s = ct.tf('s') #tf is a function that creates a transfer function and s is te laplace variable 
results = {}

for r in r_values:
    rlc_tf = s/(l*s**2 + r*s + 1/c)  #this creates the transfer function
    result = ct.step_response(rlc_tf, T=np.linspace(0, 10, 1000))
    results[r] = result

    info = ct.step_info(rlc_tf)
    print(info)
    print(f"R = {r} Ohms -> Peak: {info['Peak']:.3f} A at {info['PeakTime']:.3f} s, "
          f"Settling Time: {info['SettlingTime']:.3f} s")

plt.figure()
for r, result in results.items():
    plt.plot(result.time, result.outputs.squeeze(), label=f"R = {r} Ohms")

plt.xlabel("Time (s)")
plt.ylabel("Current i (A)")
plt.title("Series RLC circuit: Effect of Resistance on Current Response after a 1V step")
plt.legend()
plt.show()

