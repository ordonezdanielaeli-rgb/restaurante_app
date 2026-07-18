from modelos.producto import Producto
class Bebida(Producto):
    """Clase hija que representa una bebida hereda de Producto"""
    def __init__(
            self, 
            codigo: str,
            nombre: str, 
            categoria: str,
            precio: float,
            tamaño: str,
            tipo_envase: str
    ) -> None:
        # Llamada al constructor de la clase padre
        super().__init__(codigo, nombre, categoria, precio)
        self.tamaño = tamaño
        self.tipo_envase = tipo_envase
    def mostrar_informacion(self) -> str:
        """Sobrescribe el metodo para agregar datos especificos de bebida"""
        info_base = super ().mostrar_infromacion ()
        return f"{info_base} | Tamaño: {self.tamaño} | Envase: {self.tipo_envase}"       