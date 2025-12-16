import matplotlib.pyplot as plt

def F(X, Y):
    if X == 0:
        return Y + 1
    elif X > 0 and Y == 0:
        return F(X - 1, 1)
    elif X > 0 and Y > 0:
        return F(X - 1, F(X, Y - 1))

def graficar_resultados(X_values, resultados):
    plt.figure(figsize=(10, 6))
    bars = plt.bar(X_values, resultados, color='blue')
    
    # Añadir el valor numérico encima de cada barra
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height,
                 f'{int(height)}',
                 ha='center', va='bottom')
    
    plt.xlabel('Valor de X')
    plt.ylabel('Resultado de F(X, Y)')
    plt.title('Resultados de la función F(X, Y) para diferentes valores de X')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

# Ejemplo de uso
if __name__ == "__main__":
    # Pedir al usuario los valores de X e Y
    X = int(input("Ingrese el valor de X (entero no negativo): "))
    Y = int(input("Ingrese el valor de Y (entero no negativo): "))
    
    # Validar que los valores sean no negativos
    if X < 0 or Y < 0:
        print("Error: X e Y deben ser números enteros no negativos.")
    else:
        resultado = F(X, Y)
        print(f"El resultado de F({X}, {Y}) es: {resultado}")
        
        # Graficar solo el valor en X (aunque normalmente esto sería para varios valores)
        graficar_resultados([X], [resultado])