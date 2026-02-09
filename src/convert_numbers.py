"""
Programa para convertir números a binario y hexadecimal.
"""
import os
import sys
import time

EVIDENCE_DIR = os.path.join("evidences", "convert_numbers")
RESULTS_FILENAME = "ConvertionResults.txt"


def to_binary(n):
    """Algoritmo básico para conversión binaria."""
    if n == 0:
        return "0"
    res = ""
    num = int(n)
    is_negative = num < 0
    num = abs(num)
    while num > 0:
        res = str(num % 2) + res
        num //= 2
    return ("-" if is_negative else "") + res


def to_hexadecimal(n):
    """Algoritmo básico para conversión hexadecimal."""
    hex_chars = "0123456789ABCDEF"
    if n == 0:
        return "0"
    res = ""
    num = int(n)
    is_negative = num < 0
    num = abs(num)
    while num > 0:
        res = hex_chars[num % 16] + res
        num //= 16
    return ("-" if is_negative else "") + res


def main():
    """Función principal."""
    start_time = time.time()
    if len(sys.argv) < 2:
        print("Uso: python convert_numbers.py fileWithData.txt")
        return

    results = []
    try:
        with open(sys.argv[1], "r", encoding="utf-8") as file:
            for line in file:
                try:
                    val = int(float(line.strip()))
                    results.append((val, to_binary(val), to_hexadecimal(val)))
                except ValueError:
                    print(f"Error: Dato inválido: {line.strip()}")
    except FileNotFoundError:
        print(f"Error: Archivo {sys.argv[1]} no encontrado.")
        return

    elapsed_time = time.time() - start_time

    col_num = 10
    col_bin = 20
    col_hex = 12
    output_lines = [
        "--- Resultados ---",
        f"  {'Num':<{col_num}} {'Binario':<{col_bin}} {'Hex':<{col_hex}}",
        (f"  {'-' * (col_num - 2):<{col_num}} "
         f"{'-' * (col_bin - 2):<{col_bin}} "
         f"{'-' * (col_hex - 2):<{col_hex}}"),
    ]
    for r in results:
        output_lines.append(f"  {r[0]:<{col_num}} {r[1]:<{col_bin}} {r[2]:<{col_hex}}")
    output_lines.append("--------------------")
    output_lines.append(f"  Tiempo ejecución:   {elapsed_time:.4f} s")
    output = "\n".join(output_lines)

    print(output)
    os.makedirs(EVIDENCE_DIR, exist_ok=True)
    results_path = os.path.join(EVIDENCE_DIR, RESULTS_FILENAME)
    with open(results_path, "w", encoding="utf-8") as f:
        f.write(output)
    print(f"Evidencia guardada en: {results_path}")


if __name__ == "__main__":
    main()
