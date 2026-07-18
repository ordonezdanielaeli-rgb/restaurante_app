from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante
def mostrar_menu() -> None:
     """Muestra el menú principal del sistema"""
     print("\n" + "="*40)
     print("        SISTEMA DE RESTAURANTE")
     print("="*40)
     print("1. Registrar producto")
     print("2. Registrar bebida")
     print("3. Registrar cliente")
     print("-"*40)
     print("4. Listar productos")
     print("5. Listar clientes")
     print("-"*40)
     print("6. Salir")
def registrar_producto(restaurante: Restaurante) -> None:
     """Solicita datos y registra un producto común"""
     print("\n--- Registrar Producto ---")
     codigo = input("Ingrese código: ").strip()
     nombre = input("Ingrese nombre: ").strip()
     categoria = input("Ingrese categoría: ").strip()  

     try:
         precio = float(input("Ingrese precio: ").strip())
         producto = Producto(codigo, nombre, categoria, precio)
         if restaurante.registrar_producto(producto):
             print("✅ Producto registrado correctamente!")
         else:
            print("❌ Error: El código ya se encuentra registrado.")
     except ValueError:
         print("❌ Error: El precio debe ser un número.")
def registrar_bebida(restaurante: Restaurante) -> None:
     """Solicita datos y registra una bebida"""
     print("\n--- Registrar Bebida ---")
     codigo = input("Ingrese código: ").strip()
     nombre = input("Ingrese nombre: ").strip()
     categoria = input("Ingrese categoría: ").strip()
     
     try:
         precio = float(input("Ingrese precio: ").strip())
         tamaño = input("Ingrese tamaño (ej: 500ml, 1L): ").strip()
         tipo_envase = input("Ingrese tipo de envase (ej: Botella, Lata): ").strip()
         
         bebida = Bebida(codigo, nombre, categoria, precio, tamaño, tipo_envase)
         
         if restaurante.registrar_producto(bebida):
             print("✅ Bebida registrada correctamente!")
         else:
             print("❌ Error: El código ya se encuentra registrado.")
     except ValueError:
         print("❌ Error: El precio debe ser un número.")
def registrar_cliente(restaurante: Restaurante) -> None:
     """Solicita datos y registra un cliente"""
     print("\n--- Registrar Cliente ---")
     identificacion = input("Ingrese identificación: ").strip()
     nombre = input("Ingrese nombre completo: ").strip()
     correo = input("Ingrese correo electrónico: ").strip()
     cliente = Cliente(identificacion, nombre, correo)
     if restaurante.registrar_cliente(cliente):
         print("✅ Cliente registrado correctamente!")
     else:
         print("❌ Error: La identificación ya se encuentra registrada.")
def listar_productos(restaurante: Restaurante) -> None:
     """Muestra todos los productos y bebidas registrados"""
     print("\n--- Lista de Productos ---")
     lista = restaurante.listar_productos()
     if not lista:
         print("No hay productos registrados.")
         return
     
     for indice, info in enumerate(lista, 1):
         print(f"{indice}. {info}")
def listar_clientes(restaurante: Restaurante) -> None:
     """Muestra todos los clientes registrados"""
     print("\n--- Lista de Clientes ---")
     lista = restaurante.listar_clientes()
     
     if not lista:
         print("No hay clientes registrados.")
         return
     
     for indice, info in enumerate(lista, 1):
         print(f"{indice}. {info}")
def main() -> None:
     """Función principal que ejecuta el programa"""
     restaurante = Restaurante()
     
     while True:
         mostrar_menu()
         opcion = input("\nSeleccione una opción: ").strip()
         
         if opcion == "1":registrar_producto(restaurante)
         elif opcion == "2":registrar_bebida(restaurante)
         elif opcion == "3":registrar_cliente(restaurante)
         elif opcion == "4":listar_productos(restaurante)
         elif opcion == "5":listar_clientes(restaurante)
         elif opcion == "6":
             print("\n👋 Saliendo del sistema...")
             break
         else:
             print("\n⚠️ Opción no válida. Intente nuevamente.")
if __name__ == "__main__":
    main()