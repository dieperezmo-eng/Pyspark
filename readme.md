# PySpark 4.1 + WSL2 + VS Code (Guía Oficial del Proyecto)

![Spark](https://img.shields.io/badge/Spark-4.1.0-orange)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Java](https://img.shields.io/badge/Java-17-red)
![WSL](https://img.shields.io/badge/WSL2-Ubuntu-green)
![Status](https://img.shields.io/badge/status-stable-brightgreen)

Repositorio base para trabajar **PySpark 4.1** en **WSL2 (Ubuntu)** usando **VS Code + Jupyter**, sin conflictos entre Windows y Linux.

---

## 🚀 Quickstart (2 minutos)

```bash
# 1. Clonar repo (desde WSL)
git clone <repo-url>
cd Pyspark

# 2. Crear entorno virtual
python3 -m venv .venv
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Verificar Java
java --version   # Debe ser Java 17

# 5. Ejecutar prueba
python tes.py
```

Si ves:

```
Spark version: 4.1.0
```

🎉 Todo está correcto.

---

## 🧠 Arquitectura Mental (CLAVE)

```text
VS Code (UI)
   ↓
WSL Ubuntu (Runtime real)
   ↓
Python 3.12 + PySpark 4.1
   ↓
Java 17 (obligatorio)
```

❌ **Nunca ejecutes Spark en PowerShell / CMD**
✅ **Todo se ejecuta dentro de WSL**

---

## 📦 Requisitos

| Componente | Versión              |
| ---------- | -------------------- |
| WSL        | WSL2 + Ubuntu 22.04+ |
| Python     | 3.12                 |
| Spark      | 4.1.0                |
| Java       | 17 (NO 11)           |
| VS Code    | Última               |

---

## ☕ Java (punto crítico)

Spark 4.x **NO funciona con Java 11**.

### Instalar Java 17 en WSL

```bash
sudo apt update
sudo apt install openjdk-17-jdk -y
```

Configurar JAVA_HOME:

```bash
echo 'export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64' >> ~/.bashrc
echo 'export PATH=$JAVA_HOME/bin:$PATH' >> ~/.bashrc
source ~/.bashrc
```

Validar:

```bash
java --version
echo $JAVA_HOME
```

---

## 🐍 Python & Dependencias

`requirements.txt`

```txt
pyspark==4.1.0
ipykernel
jupyter
```

Instalación:

```bash
pip install -r requirements.txt
```

---

## 📓 Jupyter + VS Code

Registrar kernel:

```bash
python -m ipykernel install \
  --user \
  --name pyspark-wsl \
  --display-name "PySpark 4.1 (WSL)"
```

En VS Code:

* Abrir `.ipynb`
* Seleccionar kernel **PySpark 4.1 (WSL)**

---

## 📂 Estructura del Proyecto

```text
Pyspark/
├── .venv/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── __init__.py
│   └── spark_session.py
├── notebook.ipynb
├── tes.py
├── requirements.txt
└── README.md
```

---

## 📁 Rutas de Archivos (MUY IMPORTANTE)

### ❌ Incorrecto (Windows path)

```python
"C:/Descriptiva/Pyspark/data/raw/cars.csv"
```

### ✅ Correcto (WSL path)

```python
"file:///mnt/c/Descriptiva/Pyspark/data/raw/cars.csv"
```

Spark **NO entiende** `C:` dentro de WSL.

---

## 🧪 Test de Sanidad

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("SanityCheck") \
    .getOrCreate()

print(spark.version)
spark.range(10).show()
```

---

## 💥 Errores Clásicos (y causa real)

| Error                                   | Causa                     |
| --------------------------------------- | ------------------------- |
| `UnsupportedClassVersionError`          | Java 11 con Spark 4       |
| `JAVA_GATEWAY_EXITED`                   | JAVA_HOME mal configurado |
| `No FileSystem for scheme "c"`          | Ruta Windows              |
| Funciona en terminal pero no en VS Code | Kernel incorrecto         |

---

## 🧭 Buenas Prácticas

* 🚫 No mezclar conda Windows con WSL
* ✅ Un solo Python (WSL)
* ✅ Un solo Java (WSL)
* ✅ Ejecutar todo desde VS Code **con kernel WSL**

---

## 🪐 Próximos Pasos

* MinIO + `s3a://`
* Delta / Iceberg
* Arquitectura Lakehouse
* Proyecto Z2H Data Engineering

---

## 🧠 Filosofía del Repo

> *"Primero estabiliza el runtime, luego escala la arquitectura."*

Este repo existe para que **Spark deje de ser un problema** y pase a ser una herramienta.

---

👤 Autor: Diego Perez
🔧 Curado para entornos reales (no demos)
