import itertools
import time
from collections import Counter

# --- CONFIGURACIÓN INICIAL ---
LONG_MIN = 6           # longitud mínima
LONG_MAX = 16          # longitud máxima
ANIOS = range(2018, 2031)  # años a incluir
MODO = "extendido"     # "rapido" o "extendido"

# --- Diccionario de mutaciones Leet ---
leet_map = {
    "a": ["4", "@", "a", "A"],
    "e": ["3", "€", "e", "E"],
    "i": ["1", "!", "i", "I"],
    "o": ["0", "o", "O"],
    "u": ["v", "ü", "u", "U"],
    "s": ["5", "$", "s", "S"],
    "r": ["2", "r", "R"]
}

# --- Semillas base ---
bases = ["rafael", "ruge", "rafaelruge", "rafael.ruge", "admin", "user"]

# --- Números típicos ---
numeros = ["123", "321"] + [str(y) for y in ANIOS]

# --- Símbolos comunes ---
simbolos = ["", "!", "@", "#", "$", "%", "*", "&", "?"]

# --- Contraseñas comunes ---
comunes = [
    "123456", "password", "123456789", "qwerty", "abc123", "111111",
    "123123", "000000", "letmein", "iloveyou", "welcome", "admin123"
]

# --- Payloads de seguridad ---
payloads = [
    "' OR '1'='1",
    "admin' --",
    "' OR 1=1 --",
    "<script>alert('XSS')</script>",
    "<img src=x onerror=alert(1)>"
]


def leet_mutations(word):
    """Genera variantes leet de una palabra"""
    pools = []
    for ch in word:
        if ch.lower() in leet_map:
            pools.append(leet_map[ch.lower()])
        else:
            pools.append([ch])
    return set("".join(c) for c in itertools.product(*pools))


def generar_wordlist(modo="rapido"):
    inicio = time.time()
    wordlist = set()

    # 1. Añadir comunes y payloads
    wordlist.update(comunes)
    wordlist.update(payloads)

    # 2. Variantes base + números + mutaciones leet
    for base in bases:
        variantes = {base, base.capitalize(), base.upper()} | leet_mutations(base)
        for variante in variantes:
            for num in numeros:
                wordlist.add(variante + num)
                for sym in simbolos:
                    wordlist.add(variante + sym + num)
                    wordlist.add(variante + num + sym)

    # 3. Modo extendido: combinaciones más pesadas
    if modo == "extendido":
        for combo in itertools.product(bases, numeros, simbolos, bases):
            w = combo[0] + combo[1] + combo[2] + combo[3]
            if LONG_MIN <= len(w) <= LONG_MAX:
                wordlist.add(w)

        for base in bases:
            variantes = {base, base.capitalize(), base.upper()} | leet_mutations(base)
            for variante in variantes:
                for num in numeros:
                    for sym1 in simbolos:
                        for sym2 in simbolos:
                            w = variante + sym1 + num + sym2
                            if LONG_MIN <= len(w) <= LONG_MAX:
                                wordlist.add(w)

    # Guardar wordlist en archivo
    filename = f"wordlist_{modo}_leet.txt"
    with open(filename, "w", encoding="utf-8") as f:
        for w in sorted(wordlist):
            f.write(w + "\n")

    # --- Reporte ---
    fin = time.time()
    total = len(wordlist)
    ejemplos_inicio = list(sorted(wordlist))[:10]
    ejemplos_final = list(sorted(wordlist))[-10:]

    intentos_por_seg = 500  # simulación: 500 intentos/s
    tiempo_estimado = total / intentos_por_seg

    # --- Histograma de longitudes ---
    longitudes = [len(w) for w in wordlist]
    distribucion = Counter(longitudes)
    max_count = max(distribucion.values())

    histograma = []
    for l in range(min(distribucion), max(distribucion) + 1):
        count = distribucion.get(l, 0)
        if count == 0:
            continue
        porcentaje = (count / total) * 100
        barras = "█" * (count // (max_count // 40 + 1))  # escala a 40 chars máx
        histograma.append(f"{l:2d} | {count:7d} | {porcentaje:6.2f}% | {barras}")

    reporte = []
    reporte.append("📊 --- REPORTE DE WORDLIST ---")
    reporte.append(f"📂 Archivo: {filename}")
    reporte.append(f"🔢 Total contraseñas: {total:,}")
    reporte.append(f"⏱ Tiempo de generación: {fin - inicio:.2f} segundos")
    reporte.append(f"⚡ Estimación de prueba: {tiempo_estimado/60:.2f} minutos (a 500 intentos/s)")
    reporte.append("\n🔎 Ejemplos (primeros 10):")
    reporte.extend([f"   → {e}" for e in ejemplos_inicio])
    reporte.append("\n🔎 Ejemplos (últimos 10):")
    reporte.extend([f"   → {e}" for e in ejemplos_final])
    reporte.append("\n📈 Histograma de longitudes (longitud | cantidad | % | barras):")
    reporte.extend(histograma)
    reporte.append("\n✅ Wordlist generado con éxito.\n")

    # Mostrar en consola
    print("\n".join(reporte))

    # Guardar en archivo de reporte
    report_file = f"wordlist_{modo}_leet_reporte.txt"
    with open(report_file, "w", encoding="utf-8") as f:
        f.write("\n".join(reporte))

    print(f"📝 Reporte guardado en: {report_file}")


# --- Ejecutar ---
if __name__ == "__main__":
    generar_wordlist(MODO)