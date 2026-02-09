"""
Programa para contar la frecuencia de palabras en un archivo.
"""
import os
import sys
import time

EVIDENCE_DIR = os.path.join("evidences", "word_count")
RESULTS_FILENAME = "WordCountResults.txt"


def main():
    """Función principal."""
    start_time = time.time()
    if len(sys.argv) < 2:
        print("Uso: python word_count.py fileWithData.txt")
        return

    word_counts = {}
    try:
        with open(sys.argv[1], "r", encoding="utf-8") as file:
            for line in file:
                words = line.split()
                for word in words:
                    clean_word = word.strip().lower()
                    if not clean_word:
                        print("Error: Token vacío omitido.")
                        continue
                    for char in clean_word:
                        if char.isalpha():
                            break
                    else:
                        print(f"Error: Dato inválido (no es una palabra): {word}")
                        continue
                    word_counts[clean_word] = word_counts.get(clean_word, 0) + 1
    except FileNotFoundError:
        print("Error: Archivo no encontrado.")
        return

    elapsed_time = time.time() - start_time

    col_w = (24, 10)  # palabra, frecuencia
    output_lines = [
        "--- Resultados ---",
        f"  {'Palabra':<{col_w[0]}} {'Frecuencia':<{col_w[1]}}",
        (f"  {'-' * (col_w[0] - 2):<{col_w[0]}} "
         f"{'-' * (col_w[1] - 2):<{col_w[1]}}"),
    ]
    for word, count in sorted(word_counts.items()):
        output_lines.append(f"  {word:<{col_w[0]}} {count:<{col_w[1]}}")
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
