import numpy as np
import matplotlib.pyplot as plt
import control as ct

##Simulation of a damped simple pendulum with no external torque
params = {
    "m": 1.0,
    "l": 0.5,
    "g": 9.81,
    "c": 0.1
}

def pendulum_update(t, x, u, params):
    l = params["l"]
    g = params["g"]
    m = params["m"]
    c = params["c"]

    theta, omega = x
    theta_dot = omega
    omega_dot = - (c/(m*l**2)) * omega - (g/l) * np.sin(theta)

    return [theta_dot, omega_dot]

#for creating a nonlinear input/output system.
pendulum = ct.nlsys (
    pendulum_update, #the update function..describes the system's dynamics
    states =["theta", "omega"], #since the system has no external input...the state will seve as output by default
    params = params,
    name="damped_pendulum"
)

#linearizing the system
linear_pendulum = ct.linearize (
    pendulum, #the defined non linear system we want to linearize
    xeq=[0, 0], #specifies our equilibrium state to zero for the angular position and velocity 
    ueq=[], #specifies the external input 
    params=params, #system parameters
)

print ("A matrix:")
print(linear_pendulum.A) #state pace system.matix we can access using .A

#initial conditions
x0 = [np.pi/2, 0] #90 degrees is pi/2 and 0 rad/s by the side
time = np.linspace(0, 10, 1000) #creates 1000 points between 0 and 10 seconds

response = ct.input_output_response(
    pendulum, #nonlinear system
    time, #timepoints
    X0=x0 #initial state
)

#linearized repsonse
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
plt.plot(response.time, theta, label="Nonlinear pendulum angular postion")
plt.plot(linear_response.time, linear_theta, "--", label="Linearized pendulum angular position")

plt.xlabel("Time (s)")
plt.ylabel("Angular Position (rad)")
plt.title("Damped Pendulum Angular Position vs Time")
plt.legend()
plt.grid()

#Angular velocity plot
plt.subplot(2, 1, 2)
plt.plot(response.time, omega, label="Nonlinear pendulum anguar velocity")
plt.plot(linear_response.time, linear_omega, "--", label="Linearized pendulum angular velocity" )
plt.xlabel("Time (s)")
plt.ylabel("Angular Velocity (rad/s)")
plt.title("Damped Pendulum Angular velocity vs Time ")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
