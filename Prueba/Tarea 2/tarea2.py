def contar_resenas(reviews):
    positivas = 0
    negativas = 0
    
    for review in reviews:
        rating = review['rating']
        if rating == 1:
            positivas += 1
        elif rating == -1:
            negativas += 1
    
    if positivas > negativas:
        return "Hay más reseñas positivas"
    elif negativas > positivas:
        return "Hay más reseñas negativas"
    else:
        return "Las reseñas positivas y negativas están igualadas"

# Ejemplo de uso:
reviews = [
    {'rating': 1},  # positiva
    {'rating': -1}, # negativa
    {'rating': 0},  # neutral (se ignora)
    {'rating': 1},  # positiva
    {'rating': 1},  # positiva
    {'rating': -1}, # negativa
]

resultado = contar_resenas(reviews)
print(resultado)  # Output: "Hay más reseñas positivas"