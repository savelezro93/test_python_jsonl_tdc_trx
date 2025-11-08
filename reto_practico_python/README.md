# Data Engineer test: Generar vista resumida de transacciones con origen en archivo JSONL
El presente script de Python lee y procesa un archivo en formato JSONL en el cual se registran las transacciones hechas con tarjetas, luego se genera una vista agregada por los siguientes campos:
- BIN (Bank Identification Number)
- Dia de la transaccion
- Cantidad de transacciones APROBADAS
- Monto total APROBADO

Este resumen se guarda en un archivo en formato parquet ideal para ser cargado en una base de datos SQL

# Requisitos
- Se recomienda Python 3.9 o superior
- Desde la terminal instalar dependecias usando el comando: pip install -r requirements.txt

# Ejecucion
Comando para ejecutar el script desde la carpeta global del repo con el comando: python src/main.py

# Resultado
El script genera un resultado que se almancena en la carpeta data con nombre summary.parquet

# Supuestos
Para el desarrollo de la siguiente prueba se tuvieron en cuenta los siguientes supuestos y decisiones:
- Solo se consideraron las transacciones aprobadas, identificadas desde status == "APPROVED"
- Del campo created_at que incluye fecha y hora solo se toma la fecha
- Se crea un resultado idempotente de modo que al ejecutar el script varias veces se genere el mismo resultado
- Si ya existe un archivo de salida el mismo sera reemplazado en cada ejecucion.