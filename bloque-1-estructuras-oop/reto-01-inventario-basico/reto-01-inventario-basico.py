inventario = []


inventario.append({
    "nombre": "polo",
    "precio": 12,
    "stock": 20,
})
inventario.append({
    "nombre": "Vaqueros",
    "precio": 25,
    "stock": 0,
})
inventario.append({
    "nombre": "fular",
    "precio": 5,
    "stock": 0,
})


for producto in inventario:
    if producto["stock"] > 0:
        print(producto["nombre"], producto["precio"])