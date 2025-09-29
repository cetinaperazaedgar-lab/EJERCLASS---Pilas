class Pila:
    def __init__(self):
        self.elementos = []  # la pila comienza vacía

    def esta_vacia(self):
        return len(self.elementos) == 0

    def apilar(self, elemento):
        self.elementos.append(elemento)
        print(f"Elemento '{elemento}' agregado a la pila.")

    def desapilar(self):
        if self.esta_vacia():
            print("La pila está vacía. No se puede eliminar nada.")
        else:
            elemento = self.elementos.pop()
            print(f"Elemento '{elemento}' eliminado de la pila.")

    def mostrar(self):
        if self.esta_vacia():
            print("La pila está vacía.")
        else:
            print("Contenido actual de la pila (de arriba hacia abajo):")
            for elem in reversed(self.elementos):
                print(f" - {elem}")

# Programa principal
def main():
    pila = Pila()

    while True:
        print("\n--- MENÚ PILA DINÁMICA ---")
        print("1. Agregar elemento (Push)")
        print("2. Eliminar elemento (Pop)")
        print("3. Mostrar pila")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            dato = input("Introduce el elemento: ")
            pila.apilar(dato)
        elif opcion == "2":
            pila.desapilar()
        elif opcion == "3":
            pila.mostrar()
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
