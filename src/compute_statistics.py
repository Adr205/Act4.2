"""
Programa para calcular estadísticas descriptivas de un archivo de texto
"""
import os
import sys
import time

EVIDENCE_DIR = os.path.join("evidences", "compute_statistics")
RESULTS_FILENAME = "StatisticsResults.txt"


def compute_statistics(numbers):
    """Calcula media, mediana, moda, desv. estándar y varianza (algoritmos básicos)."""
    n = len(numbers)
    if n == 0:
        return None

    # Media
    total_sum = 0
    for num in numbers:
        total_sum += num
    mean = total_sum / n

    # Mediana
    sorted_nums = sorted(numbers)
    if n % 2 == 0:
        median = (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2
    else:
        median = sorted_nums[n // 2]

    # Moda
    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1
    max_count = max(counts.values())
    mode = [k for k, v in counts.items() if v == max_count]

    # Varianza y Desviación Estándar
    sum_sq_diff = 0
    for num in numbers:
        sum_sq_diff += (num - mean) ** 2
    variance = sum_sq_diff / n
    std_dev = variance ** 0.5

    return mean, median, mode, std_dev, variance


def main():
    """Función principal."""
    start_time = time.time()
    if len(sys.argv) < 2:
        print("Uso: python compute_statistics.py fileWithData.txt")
        return

    filename = sys.argv[1]
    numbers = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                valor = line.strip()
                if not valor:
                    continue
                try:
                    numbers.append(float(valor))
                except ValueError:
                    print(f"Error: Dato inválido encontrado: {valor}")
    except FileNotFoundError:
        print(f"Error: Archivo {filename} no encontrado.")
        return

    stats = compute_statistics(numbers)
    elapsed_time = time.time() - start_time

    if stats:
        mode_str = ", ".join(f"{m:.2f}" for m in stats[2])
        res = (
            "--- Resultados ---\n"
            f"  Media:              {stats[0]:.4f}\n"
            f"  Mediana:            {stats[1]:.4f}\n"
            f"  Moda:               {mode_str}\n"
            f"  Desv. estándar:     {stats[3]:.4f}\n"
            f"  Varianza:           {stats[4]:.4f}\n"
            "--------------------\n"
            f"  Tiempo ejecución:   {elapsed_time:.4f} s"
        )
        print(res)
        os.makedirs(EVIDENCE_DIR, exist_ok=True)
        results_path = os.path.join(EVIDENCE_DIR, RESULTS_FILENAME)
        with open(results_path, "w", encoding="utf-8") as f:
            f.write(res)
        print(f"Evidencia guardada en: {results_path}")


if __name__ == "__main__":
    main()
