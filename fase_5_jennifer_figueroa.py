# fase_5_jennifer_figueroa.py
# Jennifer Figueroa Valencia
# Grupo: 770

def calcular_precio_final(productos, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de cada producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    
    Parámetros:
    productos (list): Lista de listas con [nombre, categoría, precio_base]
    categoria_objetivo (str): Categoría a la que se aplica la promoción
    umbral_precio (float): Precio mínimo para aplicar descuento
    
    Retorna:
    list: Lista con [nombre, precio_base, precio_final]
    """
    resultados = []
    
    for producto in productos:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        # Verificar si cumple las condiciones para el descuento
        if categoria == categoria_objetivo and precio_base > umbral_precio:
            precio_final = precio_base * 0.85  # 15% de descuento
        else:
            precio_final = precio_base
        
        resultados.append([nombre, precio_base, precio_final])
    
    return resultados


def mostrar_informe(resultados):
    """
    Muestra el informe con nombre, precio base y precio final de cada producto.
    """
    print("\n" + "="*60)
    print("INFORME DE PRECIOS CON PROMOCIÓN")
    print("="*60)
    print(f"{'Producto':<25} {'Precio Base':>12} {'Precio Final':>12}")
    print("-"*60)
    
    for item in resultados:
        nombre = item[0]
        precio_base = item[1]
        precio_final = item[2]
        print(f"{nombre:<25} ${precio_base:>10.2f} ${precio_final:>10.2f}")
    
    print("="*60)


# ==================== PROGRAMA PRINCIPAL ====================

# Definir la matriz de productos 
menu_restaurante = [
    ["Hamburguesa Clásica", "Comida Rápida", 15000],
    ["Pizza Familiar", "Comida Italiana", 45000],
    ["Ensalada César", "Ensaladas", 18000],
    ["Sushi Roll", "Comida Japonesa", 35000],
    ["Pasta Alfredo", "Comida Italiana", 28000],
    ["Tacos de Pollo", "Comida Mexicana", 22000],
    ["Helado Artesanal", "Postres", 12000],
    ["Café Especial", "Bebidas", 8000]
]

# Definir categoría objetivo y umbral de precio
categoria_promocion = "Comida Italiana"
umbral_precio = 30000

# Calcular precios finales
resultados = calcular_precio_final(menu_restaurante, categoria_promocion, umbral_precio)

# Mostrar el informe
mostrar_informe(resultados)