def processNumber(x):
    """
    Procesa un número entero positivo según las siguientes reglas:
    - Si es par: retorna x / 2
    - Si es impar: retorna x * 3 + 1
    
    Args:
        x (int): Número entero positivo a procesar
        
    Returns:
        float or int: Resultado del procesamiento
    """
    if x <= 0:
        raise ValueError("El número debe ser mayor que 0")
    
    if x % 2 == 0:  # Si es par
        return x / 2
    else:  # Si es impar
        return x * 3 + 1
    

def iterativeProcess(x):
    """
    Procesa iterativamente un número usando processNumber hasta llegar a 1 o menos,
    y muestra gráficamente los resultados.
    
    Args:
        x (int): Número entero positivo inicial
    """
    if x <= 0:
        raise ValueError("El número inicial debe ser mayor que 0")
    
    results = [x]  # Almacenamos todos los resultados para graficar
    current = x
    
    print("\nProceso iterativo:")
    print(f"Paso 0: {current}")
    
    step = 1
    while current > 1:
        current = processNumber(current)
        results.append(current)
        print(f"Paso {step}: {current}")
        step += 1
    
    # Visualización gráfica
    print("\nVisualización gráfica:")
    max_val = max(results)
    min_val = min(results)
    scale = 50  # Escala para la visualización
    
    for i, val in enumerate(results):
        # Normalizamos el valor para la barra gráfica
        normalized = int((val / max_val) * scale) if max_val != 0 else 0
        bar = '█' * normalized
        print(f"Paso {i:2d}: {bar} {val:.2f}")
    
    # Opcional: podríamos usar matplotlib para un gráfico más profesional
    try:
        import matplotlib.pyplot as plt
        plt.figure(figsize=(10, 5))
        plt.plot(results, 'o-')
        plt.title("Secuencia de procesamiento")
        plt.xlabel("Paso")
        plt.ylabel("Valor")
        plt.grid(True)
        plt.show()
    except ImportError:
        print("\nNota: Para una mejor visualización, instala matplotlib (pip install matplotlib)")

# Ejemplo de uso
if __name__ == "__main__":
    number = int(input("Ingrese un número entero positivo: "))
    iterativeProcess(number)