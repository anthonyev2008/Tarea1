class Producto:
    print ("Productos en stock")
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_info(self):
        print(f"{self.nombre} | Precio: ${self.precio} | Stock: {self.cantidad}")

    def aplicar_descuento(self, porcentaje):
        self.precio = self.precio - (self.precio * porcentaje / 100)
        print
        print(f"Nuevo precio de {self.nombre} con {porcentaje}% de descuento: ${self.precio:.2f}")


# Crear objetos
producto1 = Producto("Arroz", 2.25, 100)
producto2 = Producto("Aceite", 3.00, 50)

# Usar métodos
producto1.mostrar_info()
producto2.mostrar_info()

producto1.aplicar_descuento(10)
producto2.aplicar_descuento(15)