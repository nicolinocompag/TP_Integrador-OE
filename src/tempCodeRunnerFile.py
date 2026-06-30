"""
Chatbot de simulación - Proceso de Alta de Proveedores
Empresa: Constructora SRL

Estructura del proyecto:
    Proyecto/
      ├── data/
      │   └── proveedores.csv   -> base de datos simulada
      └── src/
          └── main.py           -> este archivo, punto de entrada

Ejecución: parado en cualquier directorio, correr:
    python3 src/main.py
"""

import csv
import os
import re
import sys

# --------------------------------------------------------------------
# Configuración general
# --------------------------------------------------------------------

# Rutas calculadas a partir de la ubicación de este archivo, no del
# directorio desde donde se ejecuta, para que funcionen siempre igual.
CARPETA_SRC = os.path.dirname(os.path.abspath(__file__))
CARPETA_RAIZ = os.path.dirname(CARPETA_SRC)
CARPETA_DATA = os.path.join(CARPETA_RAIZ, "data")
ARCHIVO_BD = os.path.join(CARPETA_DATA, "proveedores.csv")

ENCABEZADOS = ["razon_social", "cuit", "tipo_servicio"]

PALABRA_SALIDA = "salir"

OPCIONES_SERVICIO = {
    "1": "Materiales",
    "2": "Transporte",
    "3": "Servicios de obra",
}

# Patrón: letras (con acentos y ñ), espacios y números. Sin símbolos.
PATRON_RAZON_SOCIAL = re.compile(r"^[A-Za-zÁÉÍÓÚÑáéíóúñ0-9 ]+$")


# --------------------------------------------------------------------
# Utilidades de presentación y entrada
# --------------------------------------------------------------------

def bot_dice(mensaje):
    print(f"\n🤖 CHATBOT: {mensaje}")


def separador():
    print("-" * 64)


def verificar_salida(valor):
    """Si el usuario escribió 'salir', termina el programa por completo."""
    if valor.strip().lower() == PALABRA_SALIDA:
        bot_dice("Proceso cancelado por el usuario. ¡Hasta la próxima!")
        sys.exit(0)


def pedir_texto(etiqueta, recordatorio_salida=True):
    """
    Pide un dato de texto libre por consola. Si el usuario escribe 'salir',
    corta el programa. No permite respuestas vacías.
    """
    while True:
        sufijo = " (o escribí 'salir' para cancelar)" if recordatorio_salida else ""
        valor = input(f"👤 PROVEEDOR ({etiqueta}{sufijo}): ").strip()
        verificar_salida(valor)
        if valor:
            return valor
        bot_dice("Ese campo no puede quedar vacío. Intentá nuevamente.")


# --------------------------------------------------------------------
# Persistencia (Base de datos simulada en CSV)
# --------------------------------------------------------------------

def inicializar_base_datos():
    """Crea la carpeta 'data' y el archivo CSV con encabezados si no existen."""
    os.makedirs(CARPETA_DATA, exist_ok=True)
    if not os.path.exists(ARCHIVO_BD):
        with open(ARCHIVO_BD, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(ENCABEZADOS)


def cargar_proveedores():
    """Devuelve una lista de diccionarios con todos los proveedores registrados."""
    with open(ARCHIVO_BD, mode="r", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def proveedor_ya_registrado(cuit):
    """Busca un CUIT en la base. Devuelve el registro si existe, o None."""
    for proveedor in cargar_proveedores():
        if proveedor["cuit"] == cuit:
            return proveedor
    return None


def razon_social_ya_registrada(razon_social):
    """
    Busca una Razón Social en la base, ignorando mayúsculas/minúsculas.
    Devuelve el registro si existe, o None.
    """
    objetivo = razon_social.strip().lower()
    for proveedor in cargar_proveedores():
        if proveedor["razon_social"].strip().lower() == objetivo:
            return proveedor
    return None


def registrar_proveedor(razon_social, cuit, tipo_servicio):
    """Agrega un nuevo proveedor al final del archivo CSV."""
    with open(ARCHIVO_BD, mode="a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([razon_social, cuit, tipo_servicio])


# --------------------------------------------------------------------
# Validaciones de campos
# --------------------------------------------------------------------

def es_razon_social_valida(texto):
    """Solo letras, espacios y números. Sin símbolos."""
    return bool(PATRON_RAZON_SOCIAL.match(texto))


def normalizar_cuit(texto):
    """
    Acepta el CUIT con o sin guiones/puntos, pero exige que, una vez
    removidos los separadores, queden exactamente 11 dígitos numéricos.
    Devuelve el CUIT normalizado (solo dígitos) o None si es inválido.
    """
    solo_digitos = re.sub(r"[^0-9]", "", texto)
    if len(solo_digitos) == 11 and solo_digitos.isdigit():
        return solo_digitos
    return None


# --------------------------------------------------------------------
# Pasos del proceso de Alta de Proveedores
# --------------------------------------------------------------------

def mostrar_bienvenida():
    print("=" * 64)
    print("  CONSTRUCTORA SRL - CHATBOT DE ALTA DE PROVEEDORES")
    print("=" * 64)
    bot_dice("¡Hola! Iniciaste el proceso de Alta de Proveedores de Constructora SRL.")
    bot_dice("Te voy a pedir algunos datos. En cualquier momento podés escribir "
              f"'{PALABRA_SALIDA}' para cancelar el proceso.")
    separador()


def pedir_razon_social():
    """Pide la Razón Social, validando que solo tenga letras, espacios y números."""
    while True:
        valor = input("👤 PROVEEDOR (Razón Social, o escribí 'salir' para cancelar): ").strip()
        verificar_salida(valor)

        if not valor:
            bot_dice("Ese campo no puede quedar vacío. Intentá nuevamente.")
            continue

        if not es_razon_social_valida(valor):
            bot_dice("La Razón Social solo puede contener letras, espacios y números "
                      "(sin símbolos como -, ., &, etc.). Probemos de nuevo.")
            continue

        return valor


def verificar_razon_social_disponible():
    """
    Pide la Razón Social en un bucle: valida formato y, si ya existe en la
    base (sin distinguir mayúsculas/minúsculas), avisa y vuelve a pedirla.
    Devuelve una Razón Social disponible para alta.
    """
    while True:
        razon_social = pedir_razon_social()
        existente = razon_social_ya_registrada(razon_social)

        if existente:
            bot_dice(f"⚠️  La Razón Social '{razon_social}' ya se encuentra registrada "
                      f"(CUIT: {existente['cuit']}).")
            bot_dice("Por favor, ingresá una Razón Social distinta.")
            continue

        return razon_social


def pedir_cuit():
    """Pide el CUIT, validando que tenga 11 números sin símbolos."""
    while True:
        valor = input("👤 PROVEEDOR (CUIT, 11 números sin guiones, o escribí 'salir' para cancelar): ").strip()
        verificar_salida(valor)

        if not valor:
            bot_dice("Ese campo no puede quedar vacío. Intentá nuevamente.")
            continue

        cuit_normalizado = normalizar_cuit(valor)
        if not cuit_normalizado:
            bot_dice("El CUIT debe contener exactamente 11 números, sin símbolos. "
                      "Probemos de nuevo.")
            continue

        return cuit_normalizado


def verificar_cuit_disponible():
    """
    Pide el CUIT en un bucle: si ya existe en la base, avisa y vuelve a
    pedirlo (no corta el programa). Devuelve un CUIT disponible para alta.
    """
    while True:
        cuit = pedir_cuit()
        existente = proveedor_ya_registrado(cuit)

        if existente:
            bot_dice(f"⚠️  El CUIT {cuit} ya se encuentra registrado "
                      f"(Razón Social: {existente['razon_social']}).")
            bot_dice("Por favor, ingresá un CUIT distinto.")
            continue

        return cuit


def pedir_tipo_servicio():
    """Muestra el menú de tipos de servicio y valida la opción elegida."""
    bot_dice("¿Qué tipo de servicio brinda tu empresa?")
    print("   1) Materiales")
    print("   2) Transporte")
    print("   3) Servicios de obra")

    while True:
        valor = input("👤 PROVEEDOR (opción 1/2/3, o escribí 'salir' para cancelar): ").strip()
        verificar_salida(valor)

        if valor in OPCIONES_SERVICIO:
            return OPCIONES_SERVICIO[valor]

        bot_dice("Esa opción no es válida. Elegí 1, 2 o 3.")


def confirmar_alta(razon_social, cuit, tipo_servicio):
    separador()
    bot_dice(f"¡Listo, {razon_social}! Tu empresa fue dada de alta exitosamente "
              "como proveedor de Constructora SRL.")
    print(f"   📋 CUIT registrado: {cuit}")
    print(f"   📋 Tipo de servicio: {tipo_servicio}")
    print(f"   📋 Base de datos: data/{os.path.basename(ARCHIVO_BD)}")
    separador()


# --------------------------------------------------------------------
# Programa principal
# --------------------------------------------------------------------

def main():
    inicializar_base_datos()
    mostrar_bienvenida()

    razon_social = verificar_razon_social_disponible()
    cuit = verificar_cuit_disponible()
    tipo_servicio = pedir_tipo_servicio()

    registrar_proveedor(razon_social, cuit, tipo_servicio)
    confirmar_alta(razon_social, cuit, tipo_servicio)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Proceso interrumpido por el usuario. Hasta luego.")
        sys.exit(0)