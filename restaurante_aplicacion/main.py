# Importación de las clases desde sus respectivos módulos

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():

    # Creamos el restaurante
    restaurante = Restaurante("Sabores del Norte")

    # Creamos los productos
    producto1 = Producto("Hamburguesa de pollo", "Plato principal", 9.50)

    producto2 = Producto("Limonada natural", "Bebida", 3.00)

    producto3 = Producto("Tarta de queso", "Postre", 4.25, False)

    # Creamos los clientes
    cliente1 = Cliente("Lucía Fernández", "600123456", 4)

    cliente2 = Cliente("Diego Martín", "611987654", 7)

    # Registramos los productos
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)

    # Registramos los clientes
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # Mostramos los resultados
    print(f"RESTAURANTE: {restaurante.nombre}")

    restaurante.mostrar_productos()

    restaurante.mostrar_clientes()


# Punto de inicio del programa
if __name__ == "__main__":
    main()
    