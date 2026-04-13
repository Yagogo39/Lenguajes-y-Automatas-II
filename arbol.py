class Nodo:
    def __init__(
        self, datos, hijos=None
    ):  # Esta funcion es el constructor de la clase Nodo, que recibe los datos del nodo y los hijos del nodo, que son los nodos siguientes al nodo actual en el camino del laberinto
        self.datos = datos
        self.hijos = None
        self.padre = None
        self.costo = None
        self.set_hijos(hijos)

    def set_hijos(
        self, hijos
    ):  # Esta funcion asigna los hijos al nodo, que son los nodos siguientes al nodo actual en el camino del laberinto
        self.hijos = hijos
        if self.hijos != None:
            for h in self.hijos:
                h.padre = self

    def get_hijos(
        self,
    ):  # Esta funcion devuelve los hijos del nodo, que son los nodos siguientes al nodo actual en el camino del laberinto
        return self.hijos

    def get_padre(
        self,
    ):  # Esta funcion devuelve el padre del nodo, que es el nodo anterior al nodo actual en el camino del laberinto
        return self.padre

    def set_padre(
        self, padre
    ):  # Esta funcion asigna el padre al nodo, que es el nodo anterior al nodo actual en el camino del laberinto
        self.padre = padre

    def set_datos(
        self, datos
    ):  # Esta funcion asigna los datos al nodo, que es la posicion del nodo en el laberinto
        self.datos = datos

    def get_datos(
        self,
    ):  # Esta funcion devuelve los datos del nodo, que es la posicion del nodo en el laberinto
        return self.datos

    def set_costo(
        self, costo
    ):  # Esta funcion asigna el costo al nodo, que es la distancia desde el nodo raiz hasta el nodo actual
        self.costo = costo

    def get_costo(
        self,
    ):  # Esta funcion devuelve el costo del nodo, que es la distancia desde el nodo raiz hasta el nodo actual
        return self.costo

    def igual(
        self, nodo
    ):  # Esta funcion compara el nodo actual con otro nodo, para saber si son iguales o no
        if self.get_datos() == nodo.get_datos():
            return True
        else:
            return False

    def en_lista(
        self, lista_nodos
    ):  # Esta funcion revisa si el nodo actual esta en la lista de nodos, para evitar ciclos
        en_la_lista = False
        for n in lista_nodos:
            if self.igual(n):
                en_la_lista = True
        return en_la_lista

    def __str__(
        self,
    ):  # Esta funcion devuelve una cadena de texto con los datos del nodo, para poder imprimir el nodo de manera legible
        return str(self.get_datos())

