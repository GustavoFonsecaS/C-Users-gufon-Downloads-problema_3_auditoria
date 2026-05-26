# ============================================================
#  Nombre del estudiante : [Tu Nombre Aquí]
#  Grupo                 : [Tu Grupo UNAD]
#  Programa              : Ingeniería de Sistemas
#  Código Fuente         : Autoría propia
#  Temática              : Arreglos (Matrices) y Funciones
#  Problema 3            : Auditoría de Inventario - Reabastecimiento
# ============================================================

# ------------------------------------------------------------------
# DESCRIPCIÓN:
# Herramienta para auditar el inventario y decidir qué artículos
# necesitan ser reabastecidos. La información se almacena en una
# matriz con columnas: [Código, Nombre, Stock Actual, Stock Mínimo].
# Un módulo (función) calcula la cantidad exacta a pedir por artículo.
# ------------------------------------------------------------------


# ============================================================
#  MÓDULO / FUNCIÓN: calcular_cantidad_a_pedir
# ============================================================
# Recibe el stock actual y el stock mínimo requerido de un artículo.
# Retorna la cantidad exacta que debe pedirse:
#   - Si stock_actual < stock_minimo  --> diferencia (minimo - actual)
#   - Si stock_actual >= stock_minimo --> 0  (no se necesita pedir)
# ============================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a solicitar para reabastecer un artículo.

    Parámetros:
        stock_actual  (int): unidades disponibles actualmente.
        stock_minimo  (int): umbral mínimo requerido en inventario.

    Retorna:
        int: cantidad a pedir (0 si no es necesario reabastecer).
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir


# ============================================================
#  MATRIZ DE INVENTARIO
#  Estructura: [Código, Nombre, Stock Actual, Stock Mínimo]
#  - Cada fila es un artículo del inventario.
#  - Al menos 5 artículos según los requisitos del problema.
# ============================================================

inventario = [
    ["ART-001", "Camiseta Deportiva",      8,   20],
    ["ART-002", "Guayos Profesionales",    15,  10],
    ["ART-003", "Balón de Fútbol",          3,  15],
    ["ART-004", "Gorra con Logo",           0,  12],
    ["ART-005", "Morral Deportivo",        22,  18],
    ["ART-006", "Chaqueta Impermeable",     6,  25],
    ["ART-007", "Medias Antideslizantes",  50,  30],
]

# Índices de columnas de la matriz (para mayor claridad)
COL_CODIGO       = 0
COL_NOMBRE       = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


# ============================================================
#  PROGRAMA PRINCIPAL
# ============================================================

print("=" * 60)
print("      SISTEMA DE AUDITORÍA DE INVENTARIO")
print("      Reporte de Reabastecimiento de Artículos")
print("=" * 60)

# -- Mostrar el inventario actual completo -------------------
print("\n  INVENTARIO ACTUAL:")
print("  " + "-" * 56)
print(f"  {'Código':<10} {'Nombre':<26} {'Stock Act.':>10} {'Stock Mín.':>10}")
print("  " + "-" * 56)

for fila in inventario:
    print(f"  {fila[COL_CODIGO]:<10} {fila[COL_NOMBRE]:<26} "
          f"{fila[COL_STOCK_ACTUAL]:>10} {fila[COL_STOCK_MINIMO]:>10}")

# -- Procesamiento: calcular pedidos usando la función -------
print("\n")
print("=" * 60)
print("      LISTA DE PEDIDOS NECESARIOS")
print("=" * 60)
print(f"\n  {'Nombre del Artículo':<28} {'Cantidad a Pedir':>18}")
print("  " + "-" * 48)

hay_pedidos = False   # bandera para saber si hay al menos un pedido

for fila in inventario:
    nombre       = fila[COL_NOMBRE]
    stock_actual = fila[COL_STOCK_ACTUAL]
    stock_minimo = fila[COL_STOCK_MINIMO]

    # Llamado al módulo / función
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    if cantidad > 0:
        print(f"  {nombre:<28} {cantidad:>18} unidades")
        hay_pedidos = True

if not hay_pedidos:
    print("  Todos los artículos tienen stock suficiente.")

print("  " + "-" * 48)

# -- Resumen general -----------------------------------------
print("\n")
print("=" * 60)
print("      RESUMEN GENERAL DEL INVENTARIO")
print("=" * 60)

total_articulos      = 0
articulos_criticos   = 0   # stock actual = 0
articulos_bajos      = 0   # necesitan reabastecerse
articulos_suficientes= 0   # no necesitan pedido

for fila in inventario:
    total_articulos += 1
    cantidad = calcular_cantidad_a_pedir(fila[COL_STOCK_ACTUAL],
                                         fila[COL_STOCK_MINIMO])
    if fila[COL_STOCK_ACTUAL] == 0:
        articulos_criticos += 1
    if cantidad > 0:
        articulos_bajos += 1
    else:
        articulos_suficientes += 1

print(f"\n  Total de artículos en inventario : {total_articulos}")
print(f"  Artículos con stock suficiente   : {articulos_suficientes}")
print(f"  Artículos que necesitan pedido   : {articulos_bajos}")
print(f"  Artículos con stock en CERO      : {articulos_criticos}")

print("\n" + "=" * 60)
print("  Auditoría finalizada.")
print("=" * 60)
