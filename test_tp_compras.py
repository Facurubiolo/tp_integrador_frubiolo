import pytest

from tp_compras import (
    convertir_tipos,
    ordenar_burbuja,
    leer_registro,
    cargar_csv,
    escribir_csv,
    procesar_producto,
    procesar_sucursal,
)


# ---------- Conversion de tipos / validaciones ----------

def test_convertir_tipos_convierte_correctamente():
    reg = {"PRCANT": "5", "PRPRE": "12.50"}
    resultado = convertir_tipos(reg)
    assert resultado["PRCANT"] == 5
    assert isinstance(resultado["PRCANT"], int)
    assert resultado["PRPRE"] == 12.5
    assert isinstance(resultado["PRPRE"], float)


def test_convertir_tipos_con_datos_invalidos():
    # Una cantidad no numerica debe provocar un error
    with pytest.raises(ValueError):
        convertir_tipos({"PRCANT": "abc", "PRPRE": "10"})


# ---------- Ordenamiento ----------

def test_ordenar_burbuja_ordena_por_sucursal_y_producto():
    lista = [
        {"PRSUC": "002", "PRCOD": "B"},
        {"PRSUC": "001", "PRCOD": "Z"},
        {"PRSUC": "001", "PRCOD": "A"},
    ]
    ordenada = ordenar_burbuja(lista)
    claves = [(r["PRSUC"], r["PRCOD"]) for r in ordenada]
    assert claves == [("001", "A"), ("001", "Z"), ("002", "B")]


# ---------- Lectura de registros ----------

def test_leer_registro_devuelve_none_al_final():
    archivo = iter([])
    assert leer_registro(archivo) is None


# ---------- Calculo de totales ----------

def test_procesar_producto_acumula_unidades_e_importe():
    # El primer registro ya viene con tipos convertidos (como en el flujo real)
    reg_inicial = {"PRSUC": "001", "PRCOD": "A001", "PRCANT": 2, "PRPRE": 10.0}
    # Los siguientes registros llegan como los daria csv.DictReader (texto)
    archivo = iter([
        {"PRSUC": "001", "PRCOD": "A001", "PRCANT": "3", "PRPRE": "10.0"},
        {"PRSUC": "001", "PRCOD": "A002", "PRCANT": "1", "PRPRE": "100.0"},
    ])
    unidades, pesos, siguiente = procesar_producto(archivo, reg_inicial)
    assert unidades == 5                 # 2 + 3
    assert pesos == 50.0                 # 2*10 + 3*10
    assert siguiente["PRCOD"] == "A002"  # corta al cambiar de producto


# ---------- Producto de mayor y menor compra ----------

def test_procesar_sucursal_detecta_mayor_y_menor(capsys):
    reg_inicial = {"PRSUC": "001", "PRCOD": "A001", "PRCANT": 2, "PRPRE": 10.0}
    archivo = iter([
        {"PRSUC": "001", "PRCOD": "A001", "PRCANT": "3", "PRPRE": "10.0"},
        {"PRSUC": "001", "PRCOD": "A002", "PRCANT": "1", "PRPRE": "100.0"},
    ])
    importe, siguiente = procesar_sucursal(archivo, reg_inicial)

    salida = capsys.readouterr().out
    assert importe == 150.0          # 50 (A001) + 100 (A002)
    assert siguiente is None         # se termino el archivo
    assert "MAYOR COMPRA: A002" in salida
    assert "MENOR COMPRA: A001" in salida


# ---------- Round trip de CSV ----------

def test_escribir_y_cargar_csv(tmp_path):
    registros = [
        {"PRSUC": "001", "PRCOD": "A001", "PRFEC": "2024-01-01",
         "PRPROV": "P1", "PRCANT": 2, "PRPRE": 10.0},
    ]
    ruta = tmp_path / "datos.csv"
    escribir_csv(str(ruta), registros)

    leidos = cargar_csv(str(ruta))
    assert len(leidos) == 1
    assert leidos[0]["PRCANT"] == 2
    assert leidos[0]["PRPRE"] == 10.0
    assert leidos[0]["PRCOD"] == "A001"