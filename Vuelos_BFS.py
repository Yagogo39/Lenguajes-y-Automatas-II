#Vuelos con busqueda en amplitud

from arbol import Nodo

def buscar_solucion_BFS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodos_inicial = Nodo(estado_inicial)
    nodos_frontera.append(nodos_inicial)
    while (not solucionado) and (len(nodos_frontera) != 0):
        nodo = nodos_frontera[0] #Extraer el nodo y añadirlo a la lista de nodos visitados pop(0), es para extraer el primer nodo de la lista, ya que BFS es una busqueda en amplitud
        #Extraer nodo y añadirlo a visitados
        nodos_visitados.append(nodos_frontera.pop(0))
        if nodo.get_datos() == solucion:
            #Solucion encontrada
            solucionado = True
            return nodo
        else:
            #Expandir nodos hijos (ciudades con conexion)
            dato_nodo = nodo.get_datos()

            lista_hijos = []
            #Recorrer las conexiones del nodo actual, para crear los nodos hijos, que son las ciudades con conexion al nodo actual
            for un_hijo in conexiones[dato_nodo]:
                hijo = Nodo(un_hijo)
                lista_hijos.append(hijo)
                if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                    nodos_frontera.append(hijo)
            
            nodo.set_hijos(lista_hijos) #Asignar los nodos hijos al nodo actual, para poder seguir el camino del laberinto


if __name__ == "__main__":
    conexiones = {
        'Jiloyork': {'Celaya', 'CDMX', 'Queretaro'},
        'Sonora': {'Zacatecas', 'Sinaloa'},
        'Guanajuato': {'Aguascalientes'},
        'Oaxaca': {'Queretaro'},
        'Sinaloa': {'Celaya', 'Sonora', 'Jiloyork'},
        'Celaya': {'Jiloyork', 'Sinaloa'},
        'Zacatecas': {'Sonora', 'Monterrey', 'Queretaro'},
        'Monterrey': {'Zacatecas', 'Sinaloa'},
        'Tamaulipas': {'Queretaro'},
        'Queretaro': {'Tamaulipas', 'Zacatecas', 'Sinaloa', 'Jiloyork', 'Oaxaca'},
        'Aguascalientes': {},
        'CDMX': {}
    }

    estado_inicial = 'Jiloyork'
    solucion = 'Zacatecas'
    nodo_solucion = buscar_solucion_BFS(conexiones, estado_inicial, solucion)
    
    #Mostrar el resultado
    resultado = []
    nodo = nodo_solucion
    while nodo.get_padre() != None:
        resultado.append(nodo.get_datos())
        nodo = nodo.get_padre()
    resultado.append(estado_inicial)
    resultado.reverse()
    print(resultado)    