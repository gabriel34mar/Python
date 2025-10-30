import matplotlib.pyplot as plt
import numpy as np

def biseccion_exposicion(f, a, b, tol=1e-6, max_iter=10):
    """Método de bisección - Versión para exposición"""
    
    print("MÉTODO DE BISECCIÓN")
    print("==================")
    print(f"Buscando raíz en el intervalo [{a}, {b}]")
    print(f"f({a}) = {f(a):.3f}, f({b}) = {f(b):.3f}")
    
    if f(a) * f(b) > 0:
        print("❌ ERROR: No hay cambio de signo")
        return None
    
    print("✅ Hay cambio de signo → Puede existir raíz\n")
    
    iteracion = 0
    a_actual, b_actual = a, b
    
    while iteracion < max_iter and (b_actual - a_actual) > tol:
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
        
        print(f"Error: {(b_actual - a_actual)/2:.8f}\n")
    
    raiz = (a_actual + b_actual) / 2
    print(f"✨ Raíz aproximada: {raiz:.8f}")
    print(f"📊 Iteraciones totales: {iteracion}")
    return raiz

# Ejemplo visual
def graficar_biseccion():
    x = np.linspace(-5, 5, 100)
    y = x**3 - 5*x + 3
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='f(x) = x³ - 2x - 5')
    plt.axhline(y=0, color='k', linestyle='--', alpha=0.5)
    plt.axvline(x=2, color='r', linestyle=':', alpha=0.7, label='a = 2')
    plt.axvline(x=3, color='g', linestyle=':', alpha=0.7, label='b = 3')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.title("MÉTODO DE BISECCIÓN - Intervalo Inicial")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.show()

# Demostración
if __name__ == "__main__":
    # Mostrar gráfica primero
    graficar_biseccion()
    
    # Ejecutar método
    f = lambda x: x**3 - 2*x - 5
    raiz = biseccion_exposicion(f, 2, 3, tol=0.001)
