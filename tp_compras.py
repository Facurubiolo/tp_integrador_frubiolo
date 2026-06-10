import csv

CAMPOS = ["PRSUC", "PRCOD", "PRFEC", "PRPROV", "PRCANT", "PRPRE"]
TEMP_PATH = "temp_ordenado.csv"

Hola Mundo 
# ---------- Funciones auxiliares ----------

def convertir_tipos(reg):
    """Convierte los campos numéricos del registro."""
    reg["PRCANT"] = int(reg["PRCANT"])
    reg["PRPRE"] = float(reg["PRPRE"])
    return reg


Esta materia es computacion I
def ordenar_burbuja(lista):
    """Ordena la lista por sucursal y, dentro de cada sucursal, por producto."""
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            a, b = lista[j], lista[j + 1]
            if (a["PRSUC"], a["PRCOD"]) > (b["PRSUC"], b["PRCOD"]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


def leer_registro(archivo):
    """Lee el próximo registro del CSV. Devuelve None al llegar al final."""
    try:
        return convertir_tipos(next(archivo))
    except StopIteration:
        return None


# ---------- Ordenamiento del archivo ----------

def cargar_csv(path):
    """Carga todo el CSV en una lista de diccionarios con tipos convertidos."""
    with open(path, newline="", encoding="utf-8") as f:
        return [convertir_tipos(fila) for fila in csv.DictReader(f)]


def escribir_csv(path, lista):
    """Escribe la lista de registros en un CSV."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        for fila in lista:
            writer.writerow(fila)


def preparar_archivo(path, esta_ordenado):
    """Devuelve un archivo abierto y listo para procesar.

    Si el archivo no está ordenado, lo ordena y lo guarda en un temporal.
    """
    if not esta_ordenado:
        lista = ordenar_burbuja(cargar_csv(path))
        escribir_csv(TEMP_PATH, lista)
        return open(TEMP_PATH, newline="", encoding="utf-8")
    return open(path, newline="", encoding="utf-8")


# ---------- Procesamiento (corte de control) ----------

def procesar_producto(archivo, reg):
    """Acumula todas las compras de un mismo producto dentro de una sucursal.

    Devuelve el total de unidades, el total en pesos y el próximo registro.
    """
    sucursal = reg["PRSUC"]
    producto = reg["PRCOD"]
    totunidades = 0
    totpesos = 0

    while reg is not None and reg["PRSUC"] == sucursal and reg["PRCOD"] == producto:
        totunidades += reg["PRCANT"]
        totpesos += reg["PRCANT"] * reg["PRPRE"]
        reg = leer_registro(archivo)

    return totunidades, totpesos, reg


def procesar_sucursal(archivo, reg):
    """Procesa todos los productos de una sucursal e imprime sus subtotales.

    Devuelve el importe total de la sucursal y el próximo registro.
    """
    sucursal = reg["PRSUC"]
    totsucursal = 0       # unidades de la sucursal
    importesucursal = 0   # pesos de la sucursal
    mayor_prod = menor_prod = None
    mayor_importe = menor_importe = 0

    print(f"\nSUCURSAL: {sucursal}")

    while reg is not None and reg["PRSUC"] == sucursal:
        producto = reg["PRCOD"]
        totunidades, totpesos, reg = procesar_producto(archivo, reg)

        print(f"  PRODUCTO: {producto} | TOTUNI: {totunidades} | TOTPES: ${totpesos:.2f}")

        totsucursal += totunidades
        importesucursal += totpesos

        if mayor_prod is None or totpesos > mayor_importe:
            mayor_prod, mayor_importe = producto, totpesos
        if menor_prod is None or totpesos < menor_importe:
            menor_prod, menor_importe = producto, totpesos

    print(f"TOTAL UNIDADES SUCURSAL: {totsucursal}")
    print(f"MAYOR COMPRA: {mayor_prod} -> ${mayor_importe:.2f}")
    print(f"MENOR COMPRA: {menor_prod} -> ${menor_importe:.2f}")

    return importesucursal, reg


def procesar_archivo(archivo_final):
    """Recorre todo el archivo, sucursal por sucursal, e imprime los totales generales."""
    archivo = csv.DictReader(archivo_final)
    reg = leer_registro(archivo)

    cantsucursales = 0
    totalimporte = 0

    while reg is not None:
        importesucursal, reg = procesar_sucursal(archivo, reg)
        totalimporte += importesucursal
        cantsucursales += 1

    print("\n--- TOTALES GENERALES ---")
    print(f"CANTIDAD DE SUCURSALES: {cantsucursales}")
    print(f"TOTAL EN PESOS: ${totalimporte:.2f}")


# ---------- Programa principal ----------

def main():
    path = input("Ingrese el path del CSV: ")
    ordenado = input("El archivo está ordenado? (Y/N): ")
    esta_ordenado = ordenado.upper() != "N"

    archivo_final = preparar_archivo(path, esta_ordenado)
    try:
        procesar_archivo(archivo_final)
    finally:
        archivo_final.close()


if __name__ == "__main__":
    main()