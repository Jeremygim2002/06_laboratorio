import heapq

grafo = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

heuristica = {
    'A': 6,
    'B': 4,
    'C': 2,
    'D': 3,
    'E': 1,
    'F': 0
}

def a_star(inicio, objetivo):
    cola = [(0, inicio)]
    costos = {inicio: 0}
    padres = {inicio: None}
    visitados = set()

    while cola:
        _, actual = heapq.heappop(cola)

        if actual in visitados:
            continue
        visitados.add(actual)

        if actual == objetivo:
            break

        for vecino, costo in grafo[actual]:
            nuevo_costo = costos[actual] + costo
            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]
                heapq.heappush(cola, (prioridad, vecino))
                padres[vecino] = actual

    camino = []
    nodo = objetivo
    if nodo in costos:
        while nodo is not None:
            camino.append(nodo)
            nodo = padres[nodo]
        camino.reverse()
    
    return camino, costos.get(objetivo, float('inf'))

camino_optimo, costo_total = a_star('A', 'F')
print("Camino encontrado:", camino_optimo)
print("Costo total:", costo_total)