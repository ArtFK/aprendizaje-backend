class Producto:
    def __init__(self, nombre, precio, cantidad, categoria):
        self.nombre = nombre
        self.precio = precio 
        self.cantidad = cantidad
        self.categoria = categoria

    def resumen(self):
        return f"{self.nombre} - Precio {self.precio}€, Stock: {self.cantidad}, Categoría: {self.categoria}"

    def aplicar_descuento(self, porcentaje):
        if porcentaje > 100 or porcentaje < 1:
            return "Porcentaje aplicado no válido"
        else:
            self.precio = self.precio * (1 - porcentaje / 100)
            return "Porcentaje aplicado"


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def buscar_por_categoria(self, categoria):
        if not self.productos:
            raise ValueError("El inventario está vacío")
        else: 
            productos_filtrados = [producto for producto in self.productos if producto.categoria == categoria]
            return productos_filtrados
    
    def producto_mas_caro(self):
        if not self.productos:
            raise ValueError("El inventario está vacío")
        else:
            mas_caro = max(self.productos, key=lambda producto: producto.precio)
            return mas_caro




#CLASE PRODUCTO 

#Creamos Productos
a = Producto("Moog Sub37", 200, 2, "Teclados")
b = Producto("Moog Matriarch", 2000, 10, "Teclados")
d = Producto("Mellotron", 1000, 18, "Teclados")
c = Producto("Shure SM57", 50, 300, "Microfonos")

#Probamos los métodos definidos con los productos 
print(a.aplicar_descuento(20))
print(a.resumen())



#CLASE INVENTARIO 

#Creamos un inventario 
inv = Inventario()

#Probamos los métodos de este inventario 

#Añadimos productos al inventario 
inv.agregar_producto(a)
inv.agregar_producto(b)
inv.agregar_producto(c)
inv.agregar_producto(d)

#Filtramos por categoría 
producto_categorizado = inv.buscar_por_categoria("Microfonos")
for producto in producto_categorizado:
    print(producto.resumen())

#Filtramos por el más caro 
caro = inv.producto_mas_caro()
if caro:
    print(caro.resumen())
else:
    print("No hay productos en el inventario")