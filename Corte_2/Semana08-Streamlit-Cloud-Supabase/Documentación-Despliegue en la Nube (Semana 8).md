# 📊 Proyecto ETL – Despliegue en la Nube (Semana 8).

**Universidad:** CORHUILA  
**Programa:** Ingeniería de Sistemas – Minería de Datos  
**Semana:** 8  
**Tema:** Supabase + Streamlit Cloud + GitHub  

---

## 🚀 Descripción

En esta semana se realizó el **despliegue en la nube de un pipeline ETL**, siguiendo la guía proporcionada en clase.

Se implementó una arquitectura moderna donde:

- El código se desarrolla en **VS Code**
- Se versiona con **Git y GitHub**
- Se visualiza con **Streamlit Cloud**
- Los datos se almacenan en **Supabase (PostgreSQL)**

Todo el sistema funciona completamente en la nube, sin necesidad de servidores locales.

---

## 🧠 Arquitectura del Proyecto

El flujo de trabajo implementado fue:

1. Desarrollo local del ETL  
2. Subida del código a GitHub  
3. Despliegue automático en Streamlit Cloud  
4. Conexión a base de datos en Supabase  

📌 Esto permite tener una aplicación accesible mediante una URL pública.

---

## ☁️ Proyectos Desplegados

Durante la semana se trabajó con dos proyectos:

### 🔹 Proyecto de práctica
- **etlweatherstack**
- URL:  
👉 https://etl-weatherstack-kvky4gqwvcj7cd45i4uzag.streamlit.app

---

### 🔹 Proyecto del grupo
- **data-gods**
- URL:  
👉 https://grupo2molinaaljure-u2ljmgmyqqwwa7zher3v7y.streamlit.app/

---

## 🗄️ Base de Datos (Supabase)

Se utilizó **Supabase** como base de datos en la nube con PostgreSQL.

### 📌 Tabla 1: razas_perros

```sql
CREATE TABLE IF NOT EXISTS public.razas_perros (
    id SERIAL PRIMARY KEY,
    raza VARCHAR(200) NOT NULL UNIQUE,
    vida_min INTEGER NOT NULL,
    vida_max INTEGER NOT NULL,
    vida_promedio DOUBLE PRECISION NOT NULL,
    peso_macho_max DOUBLE PRECISION NOT NULL,
    peso_hembra_max DOUBLE PRECISION NOT NULL,
    peso_promedio DOUBLE PRECISION NOT NULL,
    categoria_peso VARCHAR(50),
    diferencia_sexual_peso DOUBLE PRECISION,
    hipoalergenico BOOLEAN,
    fecha_extraccion TIMESTAMP DEFAULT NOW(),
    fecha_creacion TIMESTAMP DEFAULT NOW()
);

### 📌 Tabla 2: metricas_etl
CREATE TABLE IF NOT EXISTS public.metricas_etl (
    id SERIAL PRIMARY KEY,
    fecha_ejecucion TIMESTAMP DEFAULT NOW(),
    registros_extraidos INTEGER NOT NULL,
    registros_guardados INTEGER NOT NULL,
    registros_fallidos INTEGER DEFAULT 0,
    tiempo_ejecucion_segundos DOUBLE PRECISION NOT NULL,
    estado VARCHAR(50) NOT NULL,
    mensaje VARCHAR(500)
);

## ⚙️ Tecnologías Utilizadas

- Python 3.11  
- Streamlit  
- Supabase (PostgreSQL)  
- SQLAlchemy  
- Git & GitHub  
- Pandas / Numpy  

---

## 🔐 Manejo de Credenciales

Las credenciales **NO se subieron al repositorio**, se manejaron mediante:

- `.env` (entorno local)  
- `Secrets` en Streamlit Cloud  

Esto garantiza seguridad en el despliegue.

---

## 🔄 Flujo de Despliegue

1. Desarrollo en local (VS Code)  
2. Commit y push a GitHub  
3. Streamlit Cloud detecta cambios  
4. Despliegue automático  
5. Conexión a Supabase  

---

## ✅ Resultados

- Aplicaciones ETL desplegadas en la nube  
- Conexión exitosa a base de datos remota  
- Visualización de datos en dashboards interactivos  
- URLs públicas accesibles desde cualquier dispositivo  

---

## 📚 Conclusión

En esta semana se logró implementar un flujo completo de ingeniería de datos en la nube, integrando:

- Backend (ETL)  
- Base de datos (Supabase)  
- Frontend (Streamlit)  

Esto permite construir soluciones reales, escalables y accesibles.

---

## 👥 Integrantes

📌 Jhon Sebastián Molina Fierro  
📌 Maria Sofia Aljure Herrera  