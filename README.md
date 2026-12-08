# Control Systems Simulations

A collection of Python-based simulations developed while learning control systems, mathematical modelling, and system response analysis.

## Projects

### 1. Mass-Spring-Damper System

**Method:** State-Space Modelling

The mass-spring-damper system is a mechanical system consisting of a mass, spring, and damper.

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

The simulation models the displacement response of the system to a 1 N step force.

**Parameters:**
- Mass: 2 kg
- Spring stiffness: 1.5 N/m
- Damping coefficient: 0.5 Ns/m

### 2. Series RLC Circuit

**Method:** Transfer Function Modelling

The series RLC circuit consists of a resistor, inductor, and capacitor.

The simulation uses the transfer function relating input voltage to output current:

$$
\frac{I(s)}{V(s)} =
\frac{s}{Ls^2 + Rs + \frac{1}{C}}
$$

It examines the current response of the circuit to a 1 V step input.

**Parameters:**
- Resistance: 2 Ω
- Inductance: 1 H
- Capacitance: 0.5 F

## Tools and Libraries

- Python
- NumPy
- Matplotlib
- Python Control Systems Library

## Purpose

These projects are part of my practical learning journey in control systems. They help develop an understanding of how physical systems can be mathematically modelled and simulated using Python.

The implementations draw on concepts and practical guidance from [Kazimbalti's Control Tutorials for Python and ROS 2](https://github.com/Kazimbalti/control-tutorials).
