class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, precio: float, disponible: bool = True):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza si el producto está disponible para pedidos."""
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} - ${self.precio:.2f} ({estado})"