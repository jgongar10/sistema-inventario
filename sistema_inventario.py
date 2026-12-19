"""Sistema básico de gestión de inventario con Programación Orientada a Objetos.

Permite gestionar productos (nombre, precio y cantidad) dentro de un inventario,
realizar búsquedas insensibles a mayúsculas/minúsculas, listar productos y calcular
el valor total del inventario mediante un menú interactivo en consola.
"""

import math


class ProductoNoEncontradoError(LookupError):
    """Excepción lanzada cuando no se encuentra un producto en el inventario."""


class Producto:
    """Representa un producto dentro del inventario."""

    def __init__(self, nombre, precio, cantidad):
        """Inicializa un producto validando sus atributos.

        Args:
            nombre (str): Nombre no vacío del producto.
            precio (float): Precio unitario mayor o igual que cero.
            cantidad (int): Cantidad en stock mayor o igual que cero.

        Raises:
            TypeError: Si algún argumento no tiene el tipo esperado.
            ValueError: Si el nombre está vacío o precio/cantidad son negativos.
        """
        if not isinstance(nombre, str):
            raise TypeError("El nombre del producto debe ser una cadena de texto.")

        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            raise ValueError("El nombre del producto no puede estar vacío.")

        self.nombre = nombre_limpio
        self.precio = 0.0
        self.cantidad = 0
        self.actualizar_precio(precio)
        self.actualizar_cantidad(cantidad)

    def actualizar_precio(self, nuevo_precio):
        """Actualiza el precio del producto validando tipo y rango (>= 0).

        Args:
            nuevo_precio (float | int): Nuevo precio unitario.

        Raises:
            TypeError: Si el precio no es un número (int o float).
            ValueError: Si el precio es negativo o no es un número finito.
        """
        if isinstance(nuevo_precio, bool) or not isinstance(nuevo_precio, (int, float)):
            raise TypeError("El precio debe ser un valor numérico (int o float).")
        if not math.isfinite(nuevo_precio):
            raise ValueError("El precio debe ser un número finito válido.")
        if nuevo_precio < 0:
            raise ValueError("El precio debe ser mayor o igual que cero.")

        self.precio = float(nuevo_precio)

    def actualizar_cantidad(self, nueva_cantidad):
        """Actualiza la cantidad disponible del producto validando tipo y rango (>= 0).

        Args:
            nueva_cantidad (int): Nueva cantidad en stock.

        Raises:
            TypeError: Si la cantidad no es un número entero (int).
            ValueError: Si la cantidad es negativa.
        """
        if isinstance(nueva_cantidad, bool) or not isinstance(nueva_cantidad, int):
            raise TypeError("La cantidad debe ser un número entero.")
        if nueva_cantidad < 0:
            raise ValueError("La cantidad debe ser mayor o igual que cero.")

        self.cantidad = nueva_cantidad

    def calcular_valor_total(self):
        """Calcula el valor total del stock de este producto (precio * cantidad).

        Returns:
            float: Valor total del producto.
        """
        return self.precio * self.cantidad

    def __str__(self):
        """Devuelve una representación legible del producto."""
        return (
            f"Producto: {self.nombre} | "
            f"Precio: {self.precio:.2f} € | "
            f"Cantidad: {self.cantidad} | "
            f"Valor total: {self.calcular_valor_total():.2f} €"
        )


class Inventario:
    """Gestiona una colección de productos y sus operaciones de inventario."""

    def __init__(self):
        """Inicializa el inventario con una lista vacía de productos."""
        self.productos = []

    def agregar_producto(self, producto):
        """Añade un objeto Producto al inventario.

        Args:
            producto (Producto): Instancia de Producto a registrar.

        Raises:
            TypeError: Si el objeto recibido no es una instancia de Producto.
            ValueError: Si ya existe un producto con el mismo nombre.
        """
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar instancias de la clase Producto.")

        if self.buscar_producto(producto.nombre) is not None:
            raise ValueError(
                f"Ya existe un producto con el nombre '{producto.nombre}' en el inventario."
            )

        self.productos.append(producto)

    def buscar_producto(self, nombre):
        """Busca un producto por nombre exacto sin distinguir mayúsculas o minúsculas.

        Args:
            nombre (str): Nombre del producto a buscar.

        Returns:
            Producto | None: El producto encontrado o None si no existe.

        Raises:
            TypeError: Si el nombre no es una cadena de texto.
            ValueError: Si el nombre está vacío.
        """
        if not isinstance(nombre, str):
            raise TypeError("El nombre de búsqueda debe ser una cadena de texto.")

        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            raise ValueError("El nombre de búsqueda no puede estar vacío.")

        nombre_normalizado = nombre_limpio.lower()
        for producto in self.productos:
            if producto.nombre.lower() == nombre_normalizado:
                return producto

        return None

    def calcular_valor_inventario(self):
        """Calcula la suma del valor total de todos los productos del inventario.

        Returns:
            float: Valor total acumulado del inventario.
        """
        return sum((producto.calcular_valor_total() for producto in self.productos), 0.0)

    def listar_productos(self):
        """Muestra por consola todos los productos registrados en el inventario."""
        if not self.productos:
            print("\nEl inventario está vacío.")
            return

        print("\n" + "=" * 70)
        print("                     LISTADO DE PRODUCTOS")
        print("=" * 70)
        for indice, producto in enumerate(self.productos, start=1):
            print(f"{indice}. {producto}")
        print("=" * 70)


def _solicitar_y_agregar_producto(inventario):
    """Solicita los datos de un producto por consola y lo agrega al inventario."""
    try:
        nombre = input("Ingrese el nombre del producto: ").strip()
        if not nombre:
            raise ValueError("El nombre del producto no puede estar vacío.")

        entrada_precio = input("Ingrese el precio del producto: ").strip()
        try:
            precio = float(entrada_precio.replace(",", "."))
        except ValueError as error:
            raise ValueError(
                "El precio debe ser un número válido (ejemplo: 19.99)."
            ) from error

        entrada_cantidad = input("Ingrese la cantidad del producto: ").strip()
        try:
            cantidad = int(entrada_cantidad)
        except ValueError as error:
            raise ValueError(
                "La cantidad debe ser un número entero válido (ejemplo: 10)."
            ) from error

        producto = Producto(nombre, precio, cantidad)
        inventario.agregar_producto(producto)
        print(f"\nProducto agregado correctamente:\n  {producto}")
    except (TypeError, ValueError) as error:
        print(f"\nError al agregar el producto: {error}")


def _solicitar_y_buscar_producto(inventario):
    """Solicita un nombre por consola y muestra el producto si existe."""
    try:
        nombre = input("Ingrese el nombre del producto a buscar: ").strip()
        producto = inventario.buscar_producto(nombre)
        if producto is None:
            raise ProductoNoEncontradoError(
                f"No se encontró ningún producto con el nombre '{nombre}'."
            )
        print(f"\nProducto encontrado:\n  {producto}")
    except (TypeError, ValueError, ProductoNoEncontradoError) as error:
        print(f"\nError en la búsqueda: {error}")


def menu_principal(inventario=None):
    """Ejecuta el menú interactivo para gestionar el inventario."""
    if inventario is None:
        inventario = Inventario()
    elif not isinstance(inventario, Inventario):
        raise TypeError("Se esperaba una instancia de la clase Inventario.")

    while True:
        print("\n" + "=" * 45)
        print("       SISTEMA DE GESTIÓN DE INVENTARIO")
        print("=" * 45)
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")
        print("=" * 45)

        try:
            opcion = input("Seleccione una opción (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nSesión finalizada. ¡Hasta pronto!")
            break

        if opcion == "1":
            try:
                _solicitar_y_agregar_producto(inventario)
            except (EOFError, KeyboardInterrupt):
                print("\nOperación cancelada.")
        elif opcion == "2":
            try:
                _solicitar_y_buscar_producto(inventario)
            except (EOFError, KeyboardInterrupt):
                print("\nOperación cancelada.")
        elif opcion == "3":
            inventario.listar_productos()
        elif opcion == "4":
            valor_total = inventario.calcular_valor_inventario()
            if not inventario.productos:
                print("\nEl inventario está vacío. Valor total: 0.00 €")
            else:
                print(f"\nValor total del inventario: {valor_total:.2f} €")
        elif opcion == "5":
            print("\nGracias por utilizar el Sistema de Gestión de Inventario. ¡Hasta pronto!")
            break
        else:
            print("\nError: Opción no válida. Por favor, elija una opción del 1 al 5.")


if __name__ == "__main__":
    inventario_principal = Inventario()
    menu_principal(inventario_principal)
