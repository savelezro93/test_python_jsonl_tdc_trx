from pathlib import Path
import pandas as pd
import json

# Funcion para generar vista agregada por BIN, Fecha, Cantidad trx aprobadas y Monto aprobado
def summary_view(input_path: str , output_path: str):
    records = []

    # lectura de la fuente de origen formato JSONL y asignacion de los campos de interes
    with open(input_path , "r" , encoding="utf-8") as f:
        for line in f:
            record = json.loads(line)

            # Condicion para filtrar transacciones aprobadas
            if record.get("status") == "APPROVED":
                bin_number = record["payment_method_type"]["extra"]["bin"]
                created_at = record["created_at"].split(" ")[0]
                amount = record["amount_in_cents"]

                records.append({
                    "bin": bin_number,
                    "dia" : created_at,
                    "monto_aprobado" : amount
                })
    
    df = pd.DataFrame(records)

    # Creacion de la vista resumen
    summary = (
        df.groupby(["bin" , "dia"], as_index=False)
        .agg(
            cantidad_trx = ("monto_aprobado","count"),
            monto_total_aprobado=("monto_aprobado","sum")
        )                           
    )

    # Validar y Asegurar la idempotencia
    Path(output_path).parent.mkdir(parents=True , exist_ok=True)
    summary.to_parquet(output_path , index=False)

    print(f"archivo generado correctamente en: {output_path}")

if __name__ == "__main__":
    input_file = "data/transactions_50k.jsonl"
    output_file = "data/summary.parquet"
    summary_view(input_file , output_file)
