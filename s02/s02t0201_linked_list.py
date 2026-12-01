
# Creando la clase nodo
from s02t0201_linked_list import Node

# Creando la clase de una lista enlazada
class SinglyLinkedList:

    # Constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Metodo de busqueda de datos en una lista
    def search(self, data):
        if self.head is None:
            return False

        for value in self.head.inter():
            if value == data:
                return True
        return False

    # Agregar un nodo al final de la lista
    def append(self, data):

        # Creo el nodo
        new_node = Node(data)

        # Si hay un tail, apuntamos el tail al nuevo nodo
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node

        # Si no hay un tail
        else:
            self.head = new_node
            self.tail = new_node

        # Se incrementa size en 1
        self.size += 1

    # Insertando en posicion intermedia
    def append_at_location(self, data, index):

        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        # Crear un nuevo nodo
        new_node = Node(data)

        # Insertar al inicio de la lista
        if index == 1:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            # Incremento el tamaño de la lista en 1
            self.size += 1
            return

        # Creando variables de control para las inserciones
        current_node = self.head
        prev = None
        position = 1

        # Transversal (recorrido) de la lista hasta la posicion deseada
        while current_node is not None and position < index:
            prev = current_node
            current_node = current_node.next
            position += 1

        # Insertar el nodo en la posicion deseada
        new_node.next = current_node
        prev.next = new_node

        # Si se inserta al final, actualizar tail
        if current_node is None:
            self.tail = new_node

        # Incremento el tamaño de la lista en 1
        self.size += 1

    # Imprimir lista
    def print_list(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Creo función principal
def main():

    # Creando una instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # Agregar elementos de la lista
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker´s yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    # Imprimir la lista
    my_list.print_list()

    print("\n---Insertando dato intermedio---\n")

    my_list.append_at_location("Salt", 2)
    my_list.print_list()

    # Buscar un dato
    print("\n---Buscando dato---")
    print(my_list.search("Sugar"))

    # Mostrar tamaño
    print("\nTamaño:", my_list.size)


# Evalúo el valor de __name__
if __name__ == "__main__":
    main()
