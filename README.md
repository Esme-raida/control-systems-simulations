# Control Systems Simulations

A collection of Python-based simulations developed while learning control systems, mathematical modelling, and system response analysis.

## Projects

### 1. Mass-Spring-Damper System

**Method:** State-Space Modelling

A mechanical system consisting of a mass, spring, and damper.

Its governing differential equation is:

$$
m\ddot{x} + b\dot{x} + kx = F(t)
$$

The system is represented using state-space equations:

$$
\dot{x} = Ax + Bu
$$

$$
y = Cx + Du
$$

The simulation models the position and velocity responses of damped and undamped systems to a 1 N step force.

**Parameters:**
- Mass: 2 kg
- Spring stiffness: 1.5 N/m
- Damping coefficient: 0.5 Ns/m (damped case)
- Damping coefficient: 0 Ns/m (undamped case)
- Applied force: 1 N step input
- Simulation time: 0–20 seconds
- Time interval: 0.01 seconds


**Observations:**
- The damped system exhibits an underdamped response, with both position and velocity oscillations gradually decreasing in amplitude.
- The damped system approaches a steady-state displacement of approximately 0.667 m, while its velocity approaches zero.
- The undamped system exhibits sustained oscillations in both position and velocity because no energy is dissipated through damping.
- Both systems have the same equilibrium position, approximately 0.667 m, but their transient responses differ due to damping.
**Simulation Results:**

**Position Response** - How the mass displacement changes over time.

![Mass-Spring-Damper Position Response](Images/mass-spring-damper_position.png)

**Velocity Response** - How the mass's rate of motion changes over time.

![Mass-Spring-Damper Velocity Response](Images/mass-spring-damper_velocity.png)
---

### 2. Series RLC Circuit

**Method:** Transfer Function Modelling

The series RLC circuit consists of a resistor, inductor, and capacitor.

The transfer function relating input voltage to output current is:

$$
\frac{I(s)}{V(s)} =
\frac{s}{Ls^2 + Rs + \frac{1}{C}}
$$

The simulation examines the current response to a 1 V step input.

**Parameters:**
- Resistance (R):	2 Ω
- Inductance (L):	1 H
- Capacitance (C):	0.5 F
- Input voltage:	1 V step
- Simulation time:	0–10 s
- Time samples:	1000

**Observations:**
- The current initially rises in response to the applied 1 V step input before gradually decreasing.
- The current approaches zero as the capacitor charges, reaching DC steady state.
- Increasing resistance reduces the peak current and increases damping.
- The circuit exhibits an underdamped response when resistance is below the critical resistance of approximately 2.828 Ω.
- At the critical resistance, the response becomes critically damped, while resistance above this value produces an overdamped response.

**Simulation Results:**
Effect of Resistance on Current Response

- `R = 0.5 Ω`: Peak current `0.548 A` at `1.063 s` (underdamped)
- `R = 2.0 Ω`: Peak current `0.322 A` at `0.768 s`
- `R = 4.0 Ω`: Peak current `0.203 A` at `0.606 s` (overdamped)

![Series RLC Circuit Response](Images/series-rlc.png)

---

### 3. Nonlinear Pendulum Simulation

**Method:** Nonlinear State-Space Modelling and Linearisation

The simple pendulum is modelled using rotational Newton's second law.

For the undamped pendulum:

$$
ml^2\ddot{\theta} + mgl\sin\theta = 0
$$

For the damped pendulum:

$$
ml^2\ddot{\theta} + c\dot{\theta} + mgl\sin\theta = 0
$$

The nonlinear models are implemented using the Python Control Systems Library. The damped pendulum is also linearised around its downward equilibrium to compare its response with the nonlinear model.

**Parameters:**
- Mass: 1 kg
- Length: 0.5 m
- Gravitational acceleration: 9.81 m/s²
- Rotational damping coefficient: 0.1

**Observations:**
1. Undamped simple pendulum
   
- The undamped pendulum oscillates continuously around its equilibrium position because there is no damping to dissipate mechanical energy.
- The angular displacement varies periodically with time.
- The nonlinear and linearised models show differences in their responses, particularly at the large initial angular displacement of 90°.
- The linearised model approximates the pendulum's behaviour near the equilibrium position but becomes less accurate at larger angular displacements.

2. Damped simple pendulum

- The pendulum's oscillation amplitude gradually decreases due to the damping effect.
- The system eventually settles at its downward equilibrium position.
- Unlike the undamped system, mechanical energy is dissipated over time through damping.
- The nonlinear and linearised models show differences, especially at larger angular displacements, because linearisation relies on the small-angle approximation.

**Simulation Results:**

![Undamped Pendulum Response](Images/Undamped_pendulum.png)

![Damped Pendulum Response](Images/Damped_pendulum.png)

---

### 4. Stability Analysis

**Method:** Transfer Function Modelling and Pole-Zero Analysis

This investigates the stability of continuous-time systems using pole-zero analysis.

Two transfer functions are examined: a stable system and an unstable system. Their poles and zeros are calculated and visualised on the complex plane using the Python Control Systems Library.

**System Transfer Functions:**

Stable system:

$$
G_1(s)=\frac{s+2}{s^3+4s^2+6s+4}
$$

Unstable system:

$$
G_2(s)=\frac{s+2}{s^2-s-2}
$$

**Parameters:**

- Stable system poles: \(-2,\ -1+j,\ -1-j\)
- Stable system zero: \(-2\)
- Unstable system poles: \(2,\ -1\)
- Unstable system zero: \(-2\)

**Observations:**

1. Stable system

- All poles have negative real parts and lie in the left-half plane.
- A pole and zero overlap at \(s=-2\), indicating pole-zero cancellation.
- The system satisfies the stability condition and is asymptotically stable.

2. Unstable system

- One pole has a positive real part (\(s=2\)) and lies in the right-half plane.
- The other pole lies in the left-half plane at \(s=-1\).
- The presence of a right-half-plane pole makes the system unstable.

**Simulation Results:**

Stable System Pole-Zero Plot

![Stable System Pole-Zero Plot](pole_zero_plot.png)

Unstable System Pole-Zero Plot

![Unstable System Pole-Zero Plot](results/unstable_pole_zero_plot.png)
## Tools and Libraries

- Python
- NumPy
- Matplotlib
- Python Control Systems Library

## Purpose

These projects are part of my practical learning journey in control systems. They help develop an understanding of how physical systems can be mathematically modelled and simulated using Python.

The implementations draw on concepts and practical guidance from [Kazimbalti's Control Tutorials for Python and ROS 2](https://github.com/Kazimbalti/control-tutorials).
