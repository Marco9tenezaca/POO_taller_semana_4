from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    restaurante = Restaurante("La Fogata Amazónica")

    # Crear y registrar productos
    plato_principal = Producto("P01", "Maito de tilapia", 7.50)
    entrada = Producto("P02", "Empanadas de verde", 3.00)
    bebida = Producto("B01", "Jugo de guayusa", 2.25)
    postre_agotado = Producto("D01", "Torta de cacao", 4.00, disponible=False)

    for prod in (plato_principal, entrada, bebida, postre_agotado):
        restaurante.registrar_producto(prod)

    # Crear y registrar clientes
    cliente_1 = Cliente("0102030405", "Andrea Loja", mesa=4)
    cliente_2 = Cliente("0109876543", "Diego Pesántez", mesa=7)

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # Simular pedidos
    print(restaurante.asignar_pedido("0102030405", "P01"))
    print(restaurante.asignar_pedido("0102030405", "B01"))
    print(restaurante.asignar_pedido("0109876543", "P02"))
    print(restaurante.asignar_pedido("0109876543", "D01"))

    # Mostrar resumen en consola
    restaurante.listar_productos()
    restaurante.listar_clientes()
    print(f"\nEstado general: {restaurante}")


if __name__ == "__main__":
    main()