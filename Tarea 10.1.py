
import numpy as np
import matplotlib.pyplot as plt


# Método de Runge-Kutta de orden 4
def rk4s(f, a, b, yo, N):

    h = (b-a)/N
    t = a
    w = yo

    m = len(yo)
    ts = np.zeros(N+1)
    sol = np.zeros((m, N+1))

    for i in range(N):
        ts[i] = t
        sol[:,i] = w

        # Incrementos del método RK4
        k1 = h*f(t, w)
        k2 = h*f(t+h/2, w+k1/2)
        k3 = h*f(t+h/2, w+k2/2)
        k4 = h*f(t+h, w+k3)

        w = w + (k1+2*k2+2*k3+k4)/6
        t = t+h

    ts[N] = t
    sol[:,N] = w

    return ts, sol


# Parámetros del péndulo
g = 9.81
L = 1


# Sistema de ecuaciones diferenciales
def f(t, y):
    return np.array([y[1], -(g/L)*np.sin(y[0])])


# Intervalo de tiempo y número de pasos
a = 0
b = 6
N = 500


# Ángulos iniciales
angulos = [0.1, 1, 3]


# Gráficos de comparación
fig, axs = plt.subplots(3, 1, figsize=(9, 10))

for i in range(len(angulos)):

    theta0 = angulos[i]
    yo = np.array([theta0, 0])

    # Solución numérica mediante RK4
    t, sol = rk4s(f, a, b, yo, N)
    theta = sol[0]

    # Aproximación de pequeñas oscilaciones
    theta_aprox = theta0*np.cos(np.sqrt(g/L)*t)

    axs[i].plot(t, theta, label='Péndulo rígido')
    axs[i].plot(t, theta_aprox, '--', label='Pequeñas oscilaciones')

    axs[i].set_title('Ángulo inicial = ' + str(theta0) + ' rad')
    axs[i].set_xlabel('Tiempo (s)')
    axs[i].set_ylabel('Ángulo (rad)')
    axs[i].legend()
    axs[i].grid()

plt.tight_layout()
plt.show()


# Nota: 7.0
# Base: 1/1; funcionamiento: 4/4; comentarios: 1/1; claridad: 1/1.
