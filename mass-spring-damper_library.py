# Method: Transfer Function and State-Space

#setups
import numpy as np #for numerical calculation and arrays
import matplotlib.pyplot as plt #this accesses the plotting module from the visualization library
import control as ct #this imports the control library for modelling control systems


#Configuring the appearance of my matplotlib plots 
plt.rcParams.update({"figure.figsize": (8, 4), "axes.grid": True})
#figure.figsize sets the figure width to 8 inches and height of 4 inches
#axes.grid True turns on grid lines in the plot

#configuring the control library 
ct.config.defaults["freqplot.dB"] = True 
#it accesses the library's default config settings and identifies the 
#setting related to frequency-response plots then True sets it to display
# magnitude in decibels by default.

#A frequency response plot is a graph used in control engineering to 
# examine how a system responds to different input frequencies.

m, k, b = 2.0, 1.5, 0.5
#Mass in kg, Spring constant in N/m, Damper in Ns/m

#The matrix/state space representation values 
# x(dot) = Ax + Bu 
# y = Cx + Du  


A = [[0, 1], [-k/m, -b/m]]
B = [[0], [1/m]]
C = [[1, 0], [0, 1]]
D = [[0], [0]]

msd_ss = ct.ss(A, B, C, D) 
#this creates a state space model for msd system from the four matrices
s = ct.tf('s') #tf is a function that creates a transfer function and s is te laplace variable 
msd_tf = 1/(m*s**2 + b*s + k ) #this creates the transfer function

result_tf = ct.step_response(msd_tf, T=np.linspace(0, 20, 2001))
#this calculates the system's response to a step input
result_ss = ct.step_response(msd_ss, T=np.linspace(0, 20, 2001))

result_tf.outputs = 2 * result_tf.outputs
result_ss.outputs = 2 * result_ss.outputs

#draws a graph with time as the x-axis values and the system response values for the y-axis
plt.plot(result_tf.time, result_tf.outputs, label="Transfer function") 
plt.plot(result_ss.time, result_ss.outputs, '--', label="State-space") #

plt.xlabel("Time (s)") #the label for the x axis 
plt.ylabel("Position x (m)") #the label for the y-axis 
plt.title("Mass-spring-damper: response to a 2N step force")
plt.legend()
plt.show()

#Simulates the response to a unit step force and plots the displacement over time

