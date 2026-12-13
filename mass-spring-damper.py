# Method: State-Space Modelling

#setups
import numpy as np #for numerical calculation and arrays
import matplotlib.pyplot as plt #this accesses the plotting module from the visualization library
import control as ct #this imports the control library for modelling control systems


#Configuring the appearance of my matplotlib plots 
plt.rcParams.update({"figure.figsize": (8, 4), "axes.grid": True})
#figure.figsize sets the figure width to 8 inches and height of 4 inches
#axes.grid True turns on grid lines in the plot

#store the results for both simulations
results = {}

#Mass in kg, Spring constant in N/m, Damper in Ns/m
m, k = 2.0, 1.5
#simulating the damped and undamped system
for b in [0.5, 0]: #0.5 for a damped system and 0 for undamped system
    A = [[0, 1], [-k/m, -b/m]]
    B = [[0], [1/m]]
    C = [[1, 0], [0, 1]]
    D = [[0], [0]]

  
    #The matrix/state space representation values 
    # x(dot) = Ax + Bu 
    # y = Cx + Du  

    msd_ss = ct.ss(A, B, C, D) #this creates a state space model for msd system from the four matrices
    #this calculates the system's response to a step input
    result_ss = ct.step_response(
          msd_ss, T=np.linspace(0, 20, 2001)
    )

    #storing each simulation result
    results[b] = result_ss

#retrieving both simulation results
damped = results[0.5]
undamped = results[0]


#plotting position vs time
plt.figure()
plt.plot(damped.time, damped.outputs[0].squeeze(), label="Damped system (b = 0.5)")
plt.plot(undamped.time, undamped.outputs[0].squeeze(), "--", label="Undamped system (b = 0)" )
plt.xlabel("Time (s)") #the label for the x axis 
plt.ylabel("Position (m)") #the label for the y-axis 
plt.title("Mass-Spring-Damper: Position Response to 1 N Step Force")
plt.legend()
plt.show()

# Velocity comparison
plt.figure()
plt.plot(damped.time, damped.outputs[1].squeeze(), label="Damped system (b = 0.5)")
plt.plot(undamped.time, undamped.outputs[1].squeeze(), label="Undamped system (b = 0)")
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.title("Mass-Spring-Damper: Velocity Response to 1 N Step Force")
plt.legend()
plt.show()
#Simulates the response to a unit step force and plots the displacement over time

