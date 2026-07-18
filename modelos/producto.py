class Producto:
    """Clase base que representa un producto general del restaurante"""
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio 
    def mostrar_informacion(self) -> str:
        """Devuelve la informacion formateada del producto"""
        return (
            f"Codigo: {self.codigo}|"
            f"Nombre: {self.nombre}|"
            f"Categoria: {self.categoria}|"
            f"Precio: ${self.precio}|"
        )