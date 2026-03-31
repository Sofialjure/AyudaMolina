# 📊 Proyecto ETL – Corte 1

## 🎓 Información General

**Universidad:** CORHUILA  
**Programa:** Ingeniería de Sistemas – Minería de Datos  
**Asignatura:** Minería de Datos  
**Corte:** 1  
**Tema:** Desarrollo de Pipeline ETL con almacenamiento y visualización  

---

## 📌 Introducción

En el desarrollo del primer corte se abordó la construcción de un sistema completo de procesamiento de datos basado en la arquitectura ETL (Extract, Transform, Load). Este proceso permitió comprender cómo se integran diferentes tecnologías para la obtención, procesamiento, almacenamiento y visualización de datos.

El trabajo se desarrolló mediante dos proyectos:

- 🔹 **etlweatherstack:** Proyecto de prueba para comprender el flujo ETL
- 🔹 **data-dogs:** Proyecto principal donde se aplicaron los conocimientos adquiridos

A lo largo del corte se implementaron soluciones reales utilizando Python, PostgreSQL y Streamlit, permitiendo simular un entorno de trabajo similar al de un ingeniero de datos.

---

## ⚙️ Fase 1: Alistamiento del Entorno

Se inició con la configuración de un entorno de desarrollo adecuado para trabajar con herramientas de minería de datos.

### ✔️ Configuración realizada

- Instalación de **WSL (Windows Subsystem for Linux)**  
- Instalación de **Ubuntu 24**  
- Configuración de usuario Linux  
- Instalación de:
  - Python 3.11+
  - pip
  - Git
- Uso de **Visual Studio Code con extensión WSL**

### ✔️ Objetivo

Garantizar un entorno reproducible y profesional para el desarrollo del proyecto, evitando conflictos entre sistemas operativos y versiones.

---

## 🔑 Fase 2: Obtención de API Key

Se utilizó la API de **Weatherstack** para obtener datos climáticos.

### ✔️ Proceso

- Registro en la plataforma Weatherstack
- Obtención de API Key
- Prueba de conexión mediante URL
- Validación de respuesta en formato JSON

### ✔️ Importancia

El uso de APIs permite obtener datos en tiempo real, siendo una práctica fundamental en proyectos de ingeniería de datos.

---

## 🔄 Fase 3: Desarrollo del ETL Inicial

Se implementó el pipeline ETL en el proyecto **etlweatherstack**, siguiendo las tres etapas fundamentales.

---

### 🔹 Extract (Extracción)

- Uso de la librería `requests`
- Consumo de API REST
- Extracción de datos de múltiples ciudades
- Manejo de errores y validaciones

---

### 🔹 Transform (Transformación)

- Conversión de datos JSON a estructuras procesables
- Uso de **Pandas** para manipulación de datos
- Limpieza de valores nulos
- Estandarización de datos
- Creación de nuevas columnas (ej: fecha de extracción)

---

### 🔹 Load (Carga)

Inicialmente los datos fueron almacenados en:

- Archivos CSV
- Archivos JSON

Además:
- Se implementaron logs de ejecución
- Se generaron reportes básicos de datos

---

### ✔️ Resultado

Se logró construir un pipeline ETL funcional capaz de:

- Extraer datos desde una API
- Procesarlos
- Guardarlos localmente

---

## 🗄️ Fase 4: Integración con PostgreSQL

Posteriormente se migró el almacenamiento de datos a una base de datos relacional.

---

### ✔️ Instalación

- Instalación de PostgreSQL en entorno local
- Configuración del usuario `postgres`
- Creación de base de datos

---

### ✔️ Conexión con Python

Se utilizaron las librerías:

- `psycopg2`
- `SQLAlchemy`

Para establecer conexión entre el ETL y la base de datos.

---

### ✔️ Modelado de Datos

Se diseñaron tablas para almacenar la información:

- Registros de clima
- Ciudades
- Métricas del ETL

Se implementaron:

- Llaves primarias
- Relaciones entre tablas
- Índices para optimizar consultas

---

### ✔️ Integración ETL + BD

El pipeline fue modificado para:

- Insertar datos directamente en PostgreSQL
- Evitar almacenamiento en archivos
- Registrar métricas de ejecución

---

### ✔️ Ventajas obtenidas

- Mayor escalabilidad
- Integridad de datos
- Consultas más rápidas
- Mejor organización de la información

---

## 📊 Fase 5: Desarrollo de Dashboard con Streamlit

Se desarrolló una aplicación web para visualizar los datos.

---

### ✔️ Implementación

- Uso de **Streamlit**
- Integración con PostgreSQL
- Creación de interfaz web

---

### ✔️ Funcionalidades

- Visualización de:
  - Temperatura
  - Humedad
  - Velocidad del viento
- Gráficos interactivos con Plotly
- Filtros por ciudad
- Tablas dinámicas
- Métricas en tiempo real

---

### ✔️ Beneficios

- Interfaz amigable
- Visualización clara de datos
- Acceso rápido a información
- Aplicación tipo dashboard profesional

---

## 🧪 Proyecto Aplicado: data-dogs

En el proyecto **data-dogs** se aplicaron los conocimientos adquiridos en el ETL inicial.

### ✔️ Implementación

- Uso del mismo flujo ETL
- Integración con base de datos PostgreSQL
- Adaptación de estructura de datos
- Desarrollo de visualizaciones

---

## 🧠 Tecnologías Utilizadas

- Python 3.11  
- Pandas  
- Numpy  
- Requests  
- PostgreSQL  
- SQLAlchemy  
- Psycopg2  
- Streamlit  
- Plotly  
- Git & GitHub  
- WSL (Ubuntu)  

---

## 🔐 Manejo de Credenciales

Se aplicaron buenas prácticas de seguridad:

- Uso de archivo `.env`
- Exclusión mediante `.gitignore`
- No exposición de claves en el repositorio

---

## ⚠️ Dificultades Encontradas

Durante el desarrollo se presentaron diversos retos:

- Configuración inicial del entorno WSL
- Manejo de dependencias en Python
- Conexión con PostgreSQL
- Modelado de datos
- Organización del proyecto
- Manejo de credenciales

Estos inconvenientes fueron solucionados mediante pruebas, documentación y trabajo colaborativo.

---

## 📈 Resultados Obtenidos

- Pipeline ETL funcional
- Extracción de datos en tiempo real
- Procesamiento correcto de datos
- Integración con base de datos
- Dashboard interactivo funcionando
- Proyecto versionado en GitHub

---

## 📚 Conclusiones

El desarrollo del primer corte permitió comprender de manera práctica el flujo completo de datos en un sistema ETL.

Se logró integrar:

- Obtención de datos (API)
- Procesamiento (Python)
- Almacenamiento (PostgreSQL)
- Visualización (Streamlit)

Esto representa una base sólida para continuar con el despliegue en la nube y escalabilidad del sistema en el siguiente corte.

---

## 👥 Integrantes

📌 Jhon Sebastián Molina Fierro  
📌 Maria Sofia Aljure Herrera  