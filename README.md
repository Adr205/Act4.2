# Actividad 4.2 - 3 ejercicios (Python)

Tres programas en Python que procesan archivos de texto desde línea de comandos: estadísticas descriptivas, conversión numérica (binario/hex) y conteo de palabras.

## Requisitos

- Python 3.x
- pylint (para análisis estático)

## Instalación de pylint

```bash
python3 -m pip install pylint
```

## Estructura del proyecto

```
Prog1/
├── src/
│   ├── compute_statistics.py   # Ejercicio 1: media, mediana, moda, etc.
│   ├── convert_numbers.py     # Ejercicio 2: binario y hexadecimal
│   └── word_count.py           # Ejercicio 3: frecuencia de palabras
├── data/                       # Archivos de ejemplo
│   ├── stats_sample.txt
│   ├── convert_sample.txt
│   └── words_sample.txt
├── evidences/                  # Salidas guardadas por cada programa
│   ├── compute_statistics/
│   ├── convert_numbers/
│   └── word_count/
├── .pylintrc
└── README.md
```

## Uso

Todos los programas se invocan desde la raíz del proyecto pasando un archivo como argumento.

### 1. compute_statistics

Calcula media, mediana, moda, desviación estándar y varianza. El archivo debe contener un número por línea.

```bash
python3 src/compute_statistics.py data/stats_sample.txt
```

Resultado en pantalla y en `evidences/compute_statistics/StatisticsResults.txt`.

### 2. convert_numbers

Convierte números a binario y hexadecimal. El archivo debe contener un número por línea.

```bash
python3 src/convert_numbers.py data/convert_sample.txt
```

Resultado en pantalla y en `evidences/convert_numbers/ConvertionResults.txt`.

### 3. word_count

Cuenta la frecuencia de cada palabra en el archivo (palabras separadas por espacios).

```bash
python3 src/word_count.py data/words_sample.txt
```

Resultado en pantalla y en `evidences/word_count/WordCountResults.txt`.

## Análisis con pylint

Ejecutar pylint como módulo de Python (recomendado si el ejecutable `pylint` no está en el PATH):

```bash
python3 -m pylint src/compute_statistics.py
python3 -m pylint src/convert_numbers.py
python3 -m pylint src/word_count.py
```

O los tres a la vez:

```bash
python3 -m pylint src/
```

La configuración del proyecto está en `.pylintrc` (por ejemplo, longitud máxima de línea 88).
