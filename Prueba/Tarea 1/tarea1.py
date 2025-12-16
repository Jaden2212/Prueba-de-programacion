#funcion de la suma de numeros
def sumaHastaN(n):
    if n == 1:
        return n # En caso de que el numero sea 1
    
    # Fórmula matemática para sacar la suma de los numeros
    return n * (n + 1) // 2

#funcion principal
if __name__ == "__main__":
    n = int(input("Ingrese un número entero mayor que 0: "))
    
    # Verificar que el número sea mayor que 0
    while n <= 0:
        n = int(input("El número debe ser mayor que 0. Intente nuevamente: "))
    
    resultado = sumaHastaN(n) # crear e igualar la variable resultado a la funcion
    print(f"La suma de los números desde 1 hasta {n} es: {resultado}") # mostrar el resultado