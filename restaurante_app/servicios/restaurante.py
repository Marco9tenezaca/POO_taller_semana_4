from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Gestiona el catálogo de productos, clientes y registro de pedidos."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos = {}
        self.clientes = {}

    def registrar_producto(self, producto: Producto) -> None:
        """Agrega o actualiza un producto en el menú del restaurante."""
        self.productos[producto.codigo] = producto

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema."""
        self.clientes[cliente.cedula] = cliente

    def asignar_pedido(self, cedula_cliente: str, codigo_producto: str) -> str:
        """Asocia un producto disponible a un cliente registrado."""
        cliente = self.clientes.get(cedula_cliente)
        producto = self.productos.get(codigo_producto)

        if cliente is None:
            return f"Error: no existe un cliente con ID {cedula_cliente}."
        if producto is None:
            return f"Error: no existe un producto con código {codigo_producto}."
        if not producto.disponible:
            return f"Aviso: '{producto.nombre}' no está disponible en este momento."

        cliente.agregar_consumo(producto)
        return f"Pedido registrado: {cliente.nombre} -> {producto.nombre} (${producto.precio:.2f})."

    def listar_productos(self) -> None:
        """Muestra en consola los productos registrados."""
        print(f"\n--- Menú de {self.nombre} ---")
        for producto in self.productos.values():
            print(producto)

    def listar_clientes(self) -> None:
        """Muestra en consola los clientes y su consumo actual."""
        print(f"\n--- Clientes registrados en {self.nombre} ---")
        for cliente in self.clientes.values():
            print(cliente)
            for item in cliente.consumos:
                print(f"   * {item.nombre} (${item.precio:.2f})")

    def __str__(self) -> str:
        return (
            f"Restaurante '{self.nombre}' | "
            f"Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
        )