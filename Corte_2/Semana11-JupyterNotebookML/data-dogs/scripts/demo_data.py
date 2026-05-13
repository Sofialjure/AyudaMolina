#!/usr/bin/env python3
"""
demo_data.py - Genera ~750 registros sintéticos de razas de perros e
               los inserta en PostgreSQL (Supabase) para llegar a 1000 total.

Diseñado para complementar los 283 reales de la Dog API.
Los datos varían en distribución para enriquecer análisis en Jupyter.

Uso:
    python scripts/demo_data.py
"""
import sys
sys.path.insert(0, ".")

import random
import logging
from datetime import datetime, timedelta

import numpy as np
from sqlalchemy.exc import IntegrityError

from scripts.database import SessionLocal
from scripts.models import RazaPerro

# ──────────────────────────────────────────
# CONFIG
# ──────────────────────────────────────────
OBJETIVO_TOTAL = 1000
BATCH_SIZE     = 50

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

rng = np.random.default_rng(seed=42)

# ──────────────────────────────────────────
# PALETA DE NOMBRES
# ──────────────────────────────────────────
PREFIJOS = [
    "Golden", "Silver", "Black", "Arctic", "Alpine", "Royal", "Wild",
    "Swift", "Giant", "Miniature", "Imperial", "Desert", "Mountain",
    "River", "Forest", "Blue", "Dwarf", "Standard", "Toy", "Super",
    "Ancient", "Noble", "Storm", "Shadow", "Crystal", "Iron", "Frost",
    "Copper", "Ember", "Jade",
]

PAISES = [
    "German", "French", "English", "Irish", "Scottish", "Belgian",
    "Dutch", "Swiss", "Italian", "Spanish", "Australian", "Canadian",
    "American", "Russian", "Japanese", "Korean", "Chinese", "Brazilian",
    "Mexican", "Portuguese", "Nordic", "Siberian", "Afghan", "Tibetan",
    "Greek", "Turkish", "Indian", "Polish", "Czech", "Hungarian",
    "Romanian", "Croatian", "Danish", "Finnish", "Swedish", "Norwegian",
    "Icelandic", "Peruvian", "Chilean", "Colombian",
]

SUFIJOS = [
    "Retriever", "Spaniel", "Hound", "Terrier", "Shepherd", "Pointer",
    "Setter", "Pinscher", "Mastiff", "Spitz", "Doodle", "Sheepdog",
    "Collie", "Greyhound", "Bulldog", "Boxer", "Dane", "Runner",
    "Tracker", "Herder", "Coonhound", "Basset", "Husky", "Samoyed",
    "Lapdog", "Guard", "Hunter", "Companion", "Worker", "Racer",
]

# ──────────────────────────────────────────
# PERFILES DE TAMAÑO — dan variación real para Jupyter
# (peso_min, peso_max, vida_extra_min, vida_extra_max, prob_hipo)
# ──────────────────────────────────────────
PERFILES = [
    ("miniatura",  1.5,  8.0,   1,  4, 0.25),
    ("pequeño",    8.0, 15.0,   0,  3, 0.15),
    ("mediano",   15.0, 30.0,  -1,  2, 0.10),
    ("grande",    30.0, 55.0,  -2,  1, 0.05),
    ("gigante",   55.0, 95.0,  -4, -1, 0.02),
]
PESOS_PERFIL = [0.20, 0.25, 0.30, 0.15, 0.10]


# ──────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────
def categoria_peso(peso: float) -> str:
    if peso < 10:  return "Muy pequeño"
    if peso < 20:  return "Pequeño"
    if peso < 30:  return "Mediano"
    if peso < 45:  return "Grande"
    return "Gigante"


def nombre_unico(existentes: set) -> str:
    for _ in range(20_000):
        patron = int(rng.integers(0, 3))
        if patron == 0:
            n = f"{random.choice(PREFIJOS)} {random.choice(PAISES)} {random.choice(SUFIJOS)}"
        elif patron == 1:
            n = f"{random.choice(PAISES)} {random.choice(SUFIJOS)}"
        else:
            n = f"{random.choice(PREFIJOS)} {random.choice(SUFIJOS)}"
        if n not in existentes:
            existentes.add(n)
            return n
    n = f"Synthetic Breed {int(rng.integers(100_000, 999_999))}"
    existentes.add(n)
    return n


def generar_raza(nombre: str) -> dict:
    perfil = random.choices(PERFILES, weights=PESOS_PERFIL, k=1)[0]
    _, p_min, p_max, v_extra_min, v_extra_max, prob_hipo = perfil

    centro_peso = (p_min + p_max) / 2
    std_peso    = (p_max - p_min) / 4
    peso_m = float(np.clip(rng.normal(centro_peso, std_peso), p_min, p_max))
    peso_m = round(peso_m, 1)

    pct_diff = float(rng.uniform(0.05, 0.15))
    peso_f   = max(round(peso_m * (1 - pct_diff), 1), 1.0)
    peso_prom = round((peso_m + peso_f) / 2, 2)

    vida_base = max(5, round(15 - peso_prom * 0.09))
    v_low  = min(v_extra_min, v_extra_max - 1)
    v_high = max(v_extra_min + 1, v_extra_max)
    vida_min = int(np.clip(vida_base + int(rng.integers(v_low, v_high)), 4, 20))
    vida_max = vida_min + int(rng.integers(1, 6))
    vida_prom = round((vida_min + vida_max) / 2, 2)

    hipo_val = float(rng.random())
    if hipo_val < prob_hipo:
        hipoalergenico = True
    elif hipo_val < prob_hipo + 0.50:
        hipoalergenico = False
    else:
        hipoalergenico = None

    dias_atras = int(rng.integers(0, 91))
    fecha = datetime.utcnow() - timedelta(days=dias_atras)

    return {
        "raza"                  : nombre,
        "vida_min"              : vida_min,
        "vida_max"              : vida_max,
        "vida_promedio"         : vida_prom,
        "peso_macho_max"        : peso_m,
        "peso_hembra_max"       : peso_f,
        "peso_promedio"         : peso_prom,
        "categoria_peso"        : categoria_peso(peso_prom),
        "diferencia_sexual_peso": round(peso_m - peso_f, 2),
        "hipoalergenico"        : hipoalergenico,
        "fecha_extraccion"      : fecha,
        "fecha_creacion"        : fecha,
    }


# ──────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────
def generar_datos_demo(n: int = OBJETIVO_TOTAL):
    db = SessionLocal()

    try:
        existentes_db   = db.query(RazaPerro.raza).all()
        nombres_en_bd   = {r[0] for r in existentes_db}
        cantidad_actual = len(nombres_en_bd)
        logger.info(f"📦 Razas actuales en BD : {cantidad_actual}")

        faltan = n - cantidad_actual
        if faltan <= 0:
            logger.info(f"✅ Ya tienes {cantidad_actual} razas. Nada que insertar.")
            return

        logger.info(f"🎯 Faltan {faltan} razas para llegar a {n}. Generando...")

        insertados = 0
        fallidos   = 0

        for inicio in range(0, faltan, BATCH_SIZE):
            batch_n = min(BATCH_SIZE, faltan - inicio)
            objetos = []

            for _ in range(batch_n):
                nombre = nombre_unico(nombres_en_bd)
                datos  = generar_raza(nombre)
                objetos.append(RazaPerro(**datos))

            try:
                db.bulk_save_objects(objetos)
                db.commit()
                insertados += batch_n
                logger.info(f"  ✔ Lote OK — acumulado: {insertados}/{faltan}")
            except IntegrityError:
                db.rollback()
                for obj in objetos:
                    try:
                        db.add(obj)
                        db.commit()
                        insertados += 1
                    except IntegrityError:
                        db.rollback()
                        fallidos += 1

        total_final = db.query(RazaPerro).count()

        print("\n" + "=" * 50)
        print("RESUMEN GENERACIÓN DATOS DEMO — DATA-DOGS")
        print("=" * 50)
        print(f"✅ Insertados         : {insertados}")
        print(f"❌ Fallidos           : {fallidos}")
        print(f"🐾 Total en BD        : {total_final}")
        print(f"\n⚠️  Datos de DEMO (simulados). Total: {total_final} registros.")
        print("=" * 50 + "\n")

    finally:
        db.close()


if __name__ == "__main__":
    generar_datos_demo(1000)