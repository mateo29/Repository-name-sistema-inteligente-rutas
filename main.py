import heapq

# Base de conocimiento:
# Cada estación está conectada con otras estaciones.
# El número representa el tiempo estimado en minutos entre estaciones.
grafo = {
    "Portal Norte": {"Calle 187": 5},
    "Calle 187": {"Portal Norte": 5, "Calle 161": 4},
    "Calle 161": {"Calle 187": 4, "Calle 146": 6},
    "Calle 146": {"Calle 161": 6, "Calle 127": 5},
    "Calle 127": {"Calle 146": 5, "Pepe Sierra": 4},
    "Pepe Sierra": {"Calle 127": 4, "Calle 100": 6},
    "Calle 100": {"Pepe Sierra": 6, "Virrey": 3},
    "Virrey": {"Calle 100": 3, "Calle 85": 4},
    "Calle 85": {"Virrey": 4, "Heroes": 3},
    "Heroes": {"Calle 85": 3, "Calle 76": 4},
    "Calle 76": {"Heroes": 4}
}


def encontrar_mejor_ruta(grafo, inicio, destino):
    cola = [(0, inicio, [inicio])]
    visitados = set()

    while cola:
        costo_actual, estacion_actual, ruta = heapq.heappop(cola)

        if estacion_actual == destino:
            return ruta, costo_actual

        if estacion_actual in visitados:
            continue

        visitados.add(estacion_actual)

        for vecino, costo in grafo[estacion_actual].items():
            if vecino not in visitados:
                nuevo_costo = costo_actual + costo
                nueva_ruta = ruta + [vecino]
                heapq.heappush(cola, (nuevo_costo, vecino, nueva_ruta))

    return None, float("inf")


def mostrar_estaciones():
    print("Estaciones disponibles:")
    for estacion in grafo:
        print("-", estacion)


def main():
    print("Sistema inteligente para encontrar la mejor ruta")
    print("Transporte masivo local - ejemplo TransMilenio\n")

    mostrar_estaciones()

    inicio = input("\nIngrese estacion de origen: ")
    destino = input("Ingrese estacion de destino: ")

    if inicio not in grafo:
        print("La estacion de origen no existe.")
        return

    if destino not in grafo:
        print("La estacion de destino no existe.")
        return

    ruta, costo = encontrar_mejor_ruta(grafo, inicio, destino)

    if ruta:
        print("\nMejor ruta encontrada:")
        print(" -> ".join(ruta))
        print(f"Tiempo estimado: {costo} minutos")
    else:
        print("No se encontro una ruta disponible.")


if __name__ == "__main__":
    main()