# Fase 5 - Problema 4: Videoteca digital
# 1. MATRIZ: una lista donde cada elemento es otra lista (una fila)
# Formato de cada fila: [título, año, calificación, género]
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Parasite", 2019, 8.5, "Thriller"],
    ["Avatar", 2009, 7.9, "Ciencia ficción"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Cats", 2019, 3.5, "Musical"],
    ["Joker", 2019, 8.4, "Drama"],
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Oppenheimer", 2023, 8.0, "Biografía"],
]

# 2. FUNCIÓN: recibe datos, los procesa y devuelve un resultado
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    contador = 0  # el contador empieza en cero

    # Recorre la matriz: "titulo" toma el valor de cada fila, una por una
    for titulo in matriz:
        anio = titulo[1]          # posición 1 = año de lanzamiento
        calificacion = titulo[2]  # posición 2 = calificación

        # Se cuenta solo si se cumplen LAS DOS condiciones a la vez
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador = contador + 1

    return contador  # devuelve el total

# 3. CRITERIOS de popularidad y actualidad
umbral = 8
anio_limite = 2015

# 4. LLAMAR LA FUNCIÓN y guardar el resultado
total = contar_titulos(catalogo, umbral, anio_limite)

# 5. SALIDA: mostrar el informe
print("=== INFORME DE LA VIDEOTECA ===")
print(f"Criterios: calificación >= {umbral} y año >= {anio_limite}")
print(f"Total de títulos que cumplen ambos criterios: {total}")