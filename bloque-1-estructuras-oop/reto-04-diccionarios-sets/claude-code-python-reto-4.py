class Producto:
    def __init__(self, nombre, precio, cantidad, categoria):
        self.nombre = nombre
        self.precio = precio 
        self.cantidad = cantidad
        self.categoria = categoria

    def resumen(self):
        return f"{self.nombre} - Precio: {self.precio}€, Stock: {self.cantidad}, Categoría: {self.categoria}"

    def aplicar_descuento(self, porcentaje):
        if porcentaje > 100 or porcentaje < 1:
            return "Porcentaje aplicado no válido"
        else:
            self.precio = self.precio * (1 - porcentaje / 100)
            return "Porcentaje aplicado"
        
    def _validar_unidades(self, unidades):
        if unidades < 1: 
            return "Valor introducido no válido. Venta anulada."
        
    def vender(self, unidades):
        error = self._validar_unidades(unidades)
        if error: 
            return error
        elif unidades > self.cantidad:
            return "No hay Stock suficiente"
        else:
            self.cantidad -= unidades
            return f"{unidades} vendidas. Stock actual de {self.nombre}: {self.cantidad}"
        
        

class ProductoDigital(Producto):
    def __init__(self, nombre, precio, cantidad, categoria, formato):
        super().__init__(nombre, precio, cantidad, categoria)
        self.formato = formato

    def resumen(self):
        test = super().resumen()
        return f"{test}, Formato: {self.formato}"
    
    def vender(self, unidades):
        error = self._validar_unidades(unidades)
        if error: 
            return error
        else:
            return "Venta realizada"
    
        

class Inventario:
    def __init__(self):
        self.productos = {}

    def agregar_producto(self, producto): 
        self.productos[producto.nombre] = producto

    def buscar_por_categoria(self, categoria):
        if not self.productos:
            raise ValueError("El inventario está vacío")
        return [value for value in self.productos.values() if value.categoria == categoria]
    
    def producto_mas_caro(self):
        if not self.productos:
            raise ValueError("El inventario está vacío")
        return max(self.productos.values(), key=lambda producto: producto.precio)
        
    def categorias_disponibles(self):
        return {value.categoria for value in self.productos.values()}
    

#CLASE PRODUCTO 

#Creamos Productos
a = Producto("Moog Sub37", 200, 2, "Teclados")
b = Producto("Moog Matriarch", 2000, 10, "Teclados")
d = Producto("Mellotron", 1000, 18, "Teclados")
c = Producto("Shure SM57", 50, 300, "Microfonos")
e = ProductoDigital("Compresor", 50, 5, "Software", "AU")


#CLASE INVENTARIO 

#Creamos un inventario 
inv = Inventario()

#Añadimos productos al inventario 
inv.agregar_producto(a)
inv.agregar_producto(b)
inv.agregar_producto(c)
inv.agregar_producto(d)
inv.agregar_producto(e)





#REFACTOR 
for keys, values in inv.productos.items():
    print(f"{values.resumen()}")

#REFACTOR Filtramos por categoría 
producto_categorizado = inv.buscar_por_categoria("Teclados")
for producto in producto_categorizado:
    print(producto.resumen())

#REFACTOR Filtramos por producto más caro 
print(inv.producto_mas_caro().resumen())

#Ejecutamos nuevo método 
print(inv.categorias_disponibles())