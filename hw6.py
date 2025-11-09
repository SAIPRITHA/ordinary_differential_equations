"""
==============================================================
Name: Saipritha Kadam
ASU ID: 1233667580
File: hw6.py
Course: EEE 591 - Python for Rapid Engineering Solutions
--------------------------------------------------------------
Description:
  Homework M10 — Ordinary Differential Equations using odeint
  This script solves and plots three ODE problems using the
  scipy.integrate.odeint function.
==============================================================
"""

# =============================================================
# Import required packages
# =============================================================
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# =============================================================
# Problem 1: y' = cos(t); y(0) = 1
# =============================================================
def dydt_p1(y, t):
    return np.cos(t)

# define time vector
t1 = np.linspace(0, 7, 700)

# initial condition
y0_p1 = 1

# solve ODE
y_p1 = odeint(dydt_p1, y0_p1, t1)

# plot result
plt.figure()
plt.plot(t1, y_p1, label="Numerical Solution", color='b')
plt.plot(t1, np.sin(t1) + 1, '--r', label="Analytical Solution: sin(t)+1")
plt.xlabel('time t')
plt.ylabel('y(t)', rotation=0)
plt.title("Problem 1: y' = cos(t)")
plt.grid(True)
plt.legend()
plt.show()

# =============================================================
# Problem 2: y' = -y + t^2 * e^(-2t) + 10; y(0) = 0
# =============================================================
def dydt_p2(y, t):
    return -y + (t**2)*np.exp(-2*t) + 10

t2 = np.linspace(0, 7, 700)
y0_p2 = 0
y_p2 = odeint(dydt_p2, y0_p2, t2)

plt.figure()
plt.plot(t2, y_p2, color='g')
plt.xlabel('time t')
plt.ylabel('y(t)', rotation=0)
plt.title("Problem 2: y' = -y + t^2 * e^(-2t) + 10")
plt.grid(True)
plt.show()

# =============================================================
# Problem 3: y'' + 4y' + 4y = 25cos(t) + 25sin(t)
#            y(0) = 1, y'(0) = 1
# =============================================================
def derivatives_p3(Y, t):
    y = Y[0]
    yp = Y[1]
    dYdt = [yp, 25*np.cos(t) + 25*np.sin(t) - 4*yp - 4*y]
    return dYdt

t3 = np.linspace(0, 7, 700)
Y0 = [1, 1]  # [y(0), y'(0)]
Y = odeint(derivatives_p3, Y0, t3)

y_p3 = Y[:, 0]
yp_p3 = Y[:, 1]

plt.figure()
plt.plot(t3, y_p3, label='y(t)', color='m')
plt.plot(t3, yp_p3, label="y'(t)", color='c')
plt.xlabel('time t')
plt.ylabel('y, y\'', rotation=0)
plt.title("Problem 3: y'' + 4y' + 4y = 25cos(t) + 25sin(t)")
plt.legend()
plt.grid(True)
plt.show()

# =============================================================
# End of File
# =============================================================
