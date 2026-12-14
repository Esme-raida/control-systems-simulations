import numpy as np
import matplotlib.pyplot as plt
import control as ct

#Simulation an undamped simple pendulum with no external torque
params = {"l": 0.5, "g": 9.81}

def pendulum_update(t, x, u, params):
    #t - time, x - state variables, u - external input/torque, params - system parameters
    #x which is our state vector contains 2 values... X1 and X2 which are also theta and omega

    l = params["l"]
    g = params["g"]

    theta, omega = x
    theta_dot = omega
    omega_dot = -(g/l) * np.sin(theta)
    return [theta_dot, omega_dot]

#for creating a nonlinear input/output system.
pendulum = ct.nlsys (
    pendulum_update, #the update function..describes the system's dynamics
    states =["theta", "omega"], #since the system has no external input...the state will seve as output by default
    params = params,
    name="undamped_pendulum"
)

#linearizing the system around its downward equilibrium
linear_pendulum = ct.linearize ( #a linear approximation of the non-linear system (nlsys)
    pendulum, #the nonlinear system we want to linearize
    xeq=[0, 0], #specifies our equilibrium state to zero angle(position) and zero angular velocity
    ueq = [], #specifies that our model has no external input
    params=params #physical parameters of our pendulum
)

print ("A matrix:") 
print(linear_pendulum.A) 
#it returns a state-space system we access this using .A


#set the initial conditions
#assuming 90 degrees to be our starting position/angular displacement and  0 rad/s to be our angular velocity/omega

x0 = [np.pi/2, 0] #90 degrees is pi/2 and 0 rad/s by the side
time = np.linspace(0, 10, 1000) #creates 1000 points between 0 and 10 seconds

response = ct.input_output_response(
    pendulum, #nonlinear system
    time, #timepoints
    X0=x0 #initial state
)

#linearized response 
linear_response = ct.input_output_response(
    linear_pendulum,
    time,
    X0 = x0
)

theta = response.states[0] #angular position at each point
omega = response.states[1] #angular velocity at each point

linear_theta = linear_response.states[0]
linear_omega = linear_response.states[1]

plt.figure(figsize=(10, 6))

#Angular position plot
plt.subplot(2, 1, 1)
plt.plot(response.time, theta, label="Nonlinear pendulum angular position")
plt.plot(linear_response.time, linear_theta, "--", label="Linearized pendulum angular position")

plt.xlabel("Time (s)")
plt.ylabel("Angular Position (rad)")
plt.title("Undamped Pendulum Angular Position vs Time")
plt.legend()
plt.grid()

#Angular velocity plot
plt.subplot(2, 1, 2)
plt.plot(response.time, omega, label="Nonlinearized pendulum angular velocity")
plt.plot(linear_response.time, linear_omega, "--", label="Linearized pendulum angular velocity")
plt.xlabel("Time (s)")
plt.ylabel("Angular Velocity (rad/s)")
plt.title("Undamped Pendulum Angular velocity vs Time ")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
