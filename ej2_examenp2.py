import matplotlib.pyplot as plt
import numpy as np

def biseccion_exposicion(f, a, b, tol=1e-6, max_iter=50):
    """Método de bisección - Versión para exposición"""
    
    print("MÉTODO DE BISECCIÓN")
    print("==================")
    print(f"Buscando raíz en el intervalo [{a}, {b}]")
    print(f"f({a}) = {f(a):.6f}, f({b}) = {f(b):.6f}")
    
    if f(a) * f(b) > 0:
        print("❌ ERROR: No hay cambio de signo en el intervalo")
        return None
    
    print("✅ Hay cambio de signo → Puede existir raíz\n")
    
    iteracion = 0
    a_actual, b_actual = a, b
    
    while iteracion < max_iter and (b_actual - a_actual) / 2 > tol:
        iteracion += 1
        c = (a_actual + b_actual) / 2
        fc = f(c)
        
        print(f"Iteración {iteracion}:")
        print(f"a = {a_actual:.6f}, b = {b_actual:.6f}")
        print(f"Punto medio c = ({a_actual:.6f} + {b_actual:.6f})/2 = {c:.6f}")
        print(f"f(c) = {fc:.6f}")
        
        if fc == 0:
            print("🎯 ¡Raíz exacta encontrada!")
            return c
        elif f(a_actual) * fc < 0:
            b_actual = c
            print("La raíz está en [a, c] → b = c")
        else:
            a_actual = c
            print("La raíz está en [c, b] → a = c")
        
        print(f"Error: {(b_actual - a_actual)/2:.6e}\n")
    
    raiz = (a_actual + b_actual) / 2
    print(f"✨ Raíz aproximada: {raiz:.6f}")
    print(f"📊 Iteraciones totales: {iteracion}")
    return raiz

# Gráfica de la función
def graficar_funcion():
    x = np.linspace(-3, 3, 400)
    y = x**3 - 5*x + 3
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='f(T) = T^3 - 5T + 3')
    plt.axhline(y=0, color='k', linestyle='--', alpha=0.5)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.title("Gráfica de f(T) = T^3 - 5T + 3")
    plt.xlabel("T")
    plt.ylabel("f(T)")
    plt.show()

# Demostración
if __name__ == "__main__":
    
    graficar_funcion()

    f = lambda T: T**3 - 5*T + 3
    
    
    raiz = biseccion_exposicion(f, -3, 0, tol=1e-6)
