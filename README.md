# Trabajo Práctico Integrador - CI/CD

Trabajo práctico integrador sobre **Integración Continua (CI)** utilizando **Git**, **GitHub** y **GitHub Actions**, aplicado a un sistema de procesamiento de compras de un supermercado desarrollado en Python.

## Descripción del proyecto

El sistema lee un archivo CSV con las compras realizadas en distintas sucursales y, mediante un procesamiento por corte de control, calcula:

- Total de unidades e importe por producto.
- Total de unidades e importe por sucursal.
- Producto de mayor y menor compra en cada sucursal.
- Totales generales (cantidad de sucursales e importe total).

Si el archivo no está ordenado, el programa lo ordena por sucursal y producto (algoritmo Bubble Sort) antes de procesarlo.

## Estructura del repositorio

```
tp_integrador_frubiolo/
├── .github/
│   └── workflows/
│       └── ci.yml            # Pipeline de Integración Continua
├── tp_compras.py             # Código fuente del sistema
├── test_tp_compras.py        # Pruebas unitarias (pytest)
├── requirements.txt          # Dependencias del proyecto
├── .gitignore
└── README.md
```

## Formato del CSV

El archivo de entrada debe contener las siguientes columnas:

| Campo  | Descripción           |
|--------|-----------------------|
| PRSUC  | Código de sucursal    |
| PRCOD  | Código de producto    |
| PRFEC  | Fecha                 |
| PRPROV | Código de proveedor   |
| PRCANT | Cantidad              |
| PRPRE  | Precio unitario       |

## Requisitos

- Python 3.x
- pytest

## Instalación

Clonar el repositorio e instalar las dependencias:

```
pip install -r requirements.txt
```

## Uso

Ejecutar el programa e indicar el path del CSV cuando lo solicite:

```
python tp_compras.py
```

## Pruebas

Las pruebas unitarias se ejecutan con pytest:

```
pytest -v
```

Los tests cubren:

- Conversión de tipos de los registros.
- Manejo de datos inválidos.
- Ordenamiento de los registros.
- Cálculo de totales por producto.
- Detección del producto de mayor y menor compra.
- Lectura y escritura de archivos CSV.

## Integración Continua

El repositorio cuenta con una pipeline de CI definida en `.github/workflows/ci.yml` que se ejecuta automáticamente en cada push y en cada Pull Request hacia la rama `main`. La pipeline:

1. Descarga el código del repositorio.
2. Configura el entorno de Python.
3. Instala las dependencias.
4. Ejecuta las pruebas unitarias.

## Flujo de trabajo

- Cada cambio se realiza en una rama secundaria.
- Los cambios se integran a `main` mediante Pull Requests.
- La rama `main` está protegida: requiere Pull Request y que la pipeline finalice correctamente antes de hacer merge.

## Autor

Trabajo práctico integrador - Facundo Rubiolo
