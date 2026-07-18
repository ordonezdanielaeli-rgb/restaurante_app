from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from typing import List, Union, Optional
# Tipo union pra aceptar Producto o Bebida
TipoProducto = Union [Producto, Bebida]
class Restaurante:
    """Clase de servicio para administrar productos y clientes"""
    def __init__(self) -> None:
        self._productos: List[TipoProducto] = []
        self._clientes: List [Cliente] = []
        # ------------------- Gestión de Productos -------------------
    def registrar_producto(self, producto: TipoProducto) -> bool:
         """Registra un producto si el código no está repetido"""
         if self._buscar_producto_por_codigo(producto.codigo) is None:
             self._productos.append(producto)
             return True
         return False
    def _buscar_producto_por_codigo(self, codigo: str) -> Optional[TipoProducto]:
        """Busca un producto por su código (método auxiliar privado)"""
        for producto in self._productos:
             if producto.codigo == codigo:
                 return producto
        return None
    def listar_productos(self) -> List[str]:
         """Devuelve la lista de productos usando polimorfismo"""
         return [producto.mostrar_informacion() for producto in self._productos]
     # ------------------- Gestión de Clientes -------------------
    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registra un cliente si la identificación no está repetida"""
        if self._buscar_cliente_por_id(cliente.identificacion) is None:
             self._clientes.append(cliente)
             return True
        return False
    def _buscar_cliente_por_id(self, identificacion: str) -> Optional[Cliente]:
         """Busca un cliente por su identificación (método auxiliar privado)"""
         for cliente in self._clientes:
             if cliente.identificacion == identificacion:
                 return cliente
         return None
    def listar_clientes(self) -> List[str]:
         """Devuelve la lista de clientes registrados"""
         return [cliente.mostrar_informacion() for cliente in self ._clientes] 