# Problema 4 - Videoteca digital
# Francisco Sanchez Lara
# Fundamentos de Programacion - UNAD

# Matriz con siete peliculas
peliculas = [
    ["Titanic", 1997, 8.0, "Romance"],
    ["Avatar", 2009, 7.8, "Ciencia ficcion"],
    ["Interestelar", 2014, 8.6, "Ciencia ficcion"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Duna", 2021, 8.0, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 8.6, "Drama"],
    ["El padrino", 1972, 9.2, "Drama"]
]

# Criterios de seleccion
calificacion_minima = 8.0
anio_minimo = 2015

# Funcion para contar peliculas
def contar_peliculas(matriz, calificacion, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion and pelicula[1] >= anio:
            contador += 1

    return contador

# Ejecutar la funcion
resultado = contar_peliculas(
    peliculas, calificacion_minima, anio_minimo
)

# Mostrar resultados
print("VIDEOTECA DIGITAL")
print("Calificacion minima:", calificacion_minima)
print("Año minimo:", anio_minimo)
print("Peliculas que cumplen los criterios:", resultado)