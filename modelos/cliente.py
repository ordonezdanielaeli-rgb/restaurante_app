class Cliente: 
    """Clase que representa un cliente registrado"""
    def __init__(self, identificacion: str, nombre: str, correo: str) ->None:
        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo
    def mostrar_informacion(self) -> str:
        """Devuelve la informacionformateada del cliente"""
        return (
            f"ID: {self.identificaion} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )