class Cliente:
    """Representa a un cliente que realiza pedidos en el restaurante."""

    def __init__(self, cedula: str, nombre: str, mesa: int):
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.consumos = []

    def agregar_consumo(self, producto) -> None:
        """Registra un producto consumido por el cliente."""
        self.consumos.append(producto)

    def calcular_total(self) -> float:
        """Calcula el subtotal acumulado del cliente."""
        return sum(producto.precio for producto in self.consumos)

    def __str__(self) -> str:
        total = self.calcular_total()
        return f"Cliente: {self.nombre} (ID: {self.cedula}) | Mesa {self.mesa} | Total: ${total:.2f}"