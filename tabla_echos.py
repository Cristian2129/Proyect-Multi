#!/usr/bin/env python

import pandas as pd
from sodapy import Socrata

# Cliente SECOP
client = Socrata("www.datos.gov.co", None, timeout=100)

# Obtener los años disponibles
años_query = """
SELECT DISTINCT EXTRACT(YEAR FROM fecha_firma) AS anio
ORDER BY anio
"""
años = client.get("jbjy-vk9h", query=años_query)
años = [int(a['anio']) for a in años if a.get('anio')]

# Lista para guardar los datos por año
contratos_list = []

for anio in años:
    print(f"Descargando datos para el año {anio}...")
    
    query = f"""
    SELECT 
        id_contrato,
        valor_del_contrato,
        valor_pagado,
        dias_adicionados,
        fecha_firma
    WHERE EXTRACT(YEAR FROM fecha_firma) = {anio}
    """
    
    resultados = client.get("jbjy-vk9h", query=query, limit=50000)
    df_anio = pd.DataFrame.from_records(resultados)
    
    if not df_anio.empty:
        # Convertir columnas numéricas a float
        df_anio["valor_del_contrato"] = df_anio["valor_del_contrato"].astype(float)
        df_anio["valor_pagado"] = df_anio["valor_pagado"].astype(float)
        df_anio["dias_adicionados"] = df_anio["dias_adicionados"].astype(float)
        df_anio["anio"] = anio
    
        contratos_list.append(df_anio)

# Concatenar todos los años
contratos_df = pd.concat(contratos_list, ignore_index=True)

print(contratos_df.head())
