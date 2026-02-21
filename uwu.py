import os
import re

# === CAMBIA ESTA RUTA ===
carpeta = r"C:\Users\Administrator\Desktop\@UP_DAISYCLOUD_CHAMPIONING!_18_FEBRUARY_5919_ON_CHANNEL"

# Pedir palabra clave
keyword = input("Escribe la palabra clave que quieres buscar: ").lower()

archivo_salida = f"credenciales_{keyword}.txt"

patron = re.compile(
    r"(https?://[^\s]+|www\.[^\s]+)[\r\n]+Login:\s*(.+)[\r\n]+Password:\s*(.+)",
    re.IGNORECASE
)

resultados = []

# 🔥 Esto permite leer subcarpetas
for raiz, carpetas, archivos in os.walk(carpeta):
    for archivo in archivos:
        if archivo.endswith(".txt"):
            ruta_completa = os.path.join(raiz, archivo)

            with open(ruta_completa, "r", encoding="utf-8", errors="ignore") as f:
                contenido = f.read()
                coincidencias = patron.findall(contenido)

                for url, login, password in coincidencias:
                    if keyword in url.lower():
                        resultados.append((url.strip(), login.strip(), password.strip()))

# Ordenar resultados
resultados.sort(key=lambda x: x[0].lower())

with open(archivo_salida, "w", encoding="utf-8") as salida:
    for url, login, password in resultados:
        salida.write(f"{url}\nLogin: {login}\nPassword: {password}\n\n")

print(f"\nProceso terminado ✅")
print(f"Credenciales encontradas: {len(resultados)}")
print(f"Archivo creado: {archivo_salida}")
