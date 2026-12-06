def contar_titulos(catalogo, calificacion=7, año_limite=2020):
   
    contador = 0
    for titulo in catalogo:
        if titulo[2] >= calificacion and titulo[1] >= año_limite:
            contador += 1
    return contador


catalogo = [
    ["Jungle Cruise", 2021,8, "Aventura"],
    ["La Bruja", 2015, 9, "Terror"],
    ["The Creator", 2023, 6, "Ciencia ficción"],
    ["Dune: Parte Dos", 2024, 9, "Acción"],
    ["Parásitos", 2019, 10, "Drama"],
    ["Todo a la vez en todas partes", 2022, 7, "Comedia"],
    ["Puñales por la espalda: De entre los muertos", 2025, 4, "Misterio"]
]

print("Títulos que cumplen ambos criterios:", contar_titulos(catalogo))