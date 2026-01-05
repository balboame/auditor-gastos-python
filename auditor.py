import pandas as pd 
from datetime import datetime

# --- CONFIGURACIÓN DE REGLAS (El criterio del auditor) ---
LIMITE_MONTO_SOSPECHOSO = 5000 # Si un gasto supera esto, es alerta roja
DIAS_FIN_DE_SEMANA = [5, 6] # 5=Sábado, 6=Domingo (Pandas cuentas lunes =0)

print("🕵️‍♂️ Iniciando Auditoría Automatizada...")

# 1. CARGA DE DATOS
# Leemos el Excel que generamos antes
try:
  df = pd.read_excel("gastos_mensuales.xlsx")
  print(f"✅ Archivo cargado. Total de filas: {len(df)}")
except FileNotFoundError:
    print("❌ ERROR: No encuentro el archivo 'gastos_mensuales.xlsx'. Ejecuta primero el generador.")
    exit()

# 2. DETECCIÓN DE ANOMALÍAS (Lógica de Negocio)

# A. Buscar Duplicados Exactos
# keep=False nos muestra TODAS las copias del duplicado (el original y la copia)
mascara_duplicados = df.duplicated(subset=['Empleado', 'Fecha', 'Monto', 'Categoria'], keep=False)

# B. Buscar Gastos Excesivos
mascara_excesivos = df['Monto'] > LIMITE_MONTO_SOSPECHOSO

# C. Buscar Gastos en Fin de Semana
# .dt.dayofweek devuelve el número del día (Lunes =0)... Domingo=6)
mascara_finde = df['Fecha'].dt.dayofweek.isin(DIAS_FIN_DE_SEMANA)

# 3. ETIQUETADO AUTOMÁTICO
# Creamos una columna nueva para explicar el problema (si lo hay)
df['Resultado_Auditoria'] = 'OK' # Por defecto, todo esta bien

# Marcamos las anomalías (El orden importa: sobreescribimos si hay múltiples errores)
df.loc[mascara_finde, 'Resultado_Auditoria'] = 'ALERTA: Gasto en Fin de Semana'
df.loc [mascara_excesivos, 'Resultado_Auditoria'] = 'PELIGRO: Monto Excesivo'
df.loc[mascara_duplicados, 'Resultado_Auditoria'] = 'ERROR: Gasto Duplicado'

# 4. SEPARAR LO BUENO DE LO MALO
df_anomalias = df[df['Resultado_Auditoria'] != 'OK']
df_ok = df[df['Resultado_Auditoria'] == 'OK']

print("\n--- RESUMEN DE HALLAZGOS ---")
print(f"✅ Gastos Aprobados: {len(df_ok)}")
print(f"🚨 Anomalías Detectadas: {len(df_anomalias)}")
print("  - Duplicados, Fines de semana o Montos gigantes.")

# 5. EXPORTAR EL REPORTE FINAL
# Guardamos solo las anomalías en un Excel para que el jefe las revise
nombre_reporte = "Reporte_Fraude_Detectado.xlsx"
df_anomalias.to_excel(nombre_reporte, index=False)
print(f"\n📄 Reporte generado: '{nombre_reporte}'")
print("  Ábrilo para ver a los culpables.")

# --- PASO EXTRA: VISUALIZACIÓN PARA EL PORTFOLIO ---
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker

print("\n📊 Generando gráfico de auditoría...")

# Configuración visual
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(12,6))

# GRÁFICO 1: Cantidad de Gastos (OK vs Sospechosos)
sns.countplot(
    data=df,
    x='Resultado_Auditoria',
    palette='Reds_r', # Rojo para el peligro
    order=df['Resultado_Auditoria'].value_counts().index, # ORdenar del más frecuente al menos
    hue='Resultado_Auditoria',
    legend=False,
    ax=axes[0]
)
axes[0].set_title("Cantidad de Movimientos Auditados", fontsize=12, fontweight='bold')
axes[0].set_ylabel("Cantidad de Tickets")
axes[0].set_xlabel("Estado Detectado")
axes[0].tick_params(axis='x', rotation=45) # Rotamos las etiquetas para que se lean bien

#GRÁFICO 2: Dinero en Riesgo (Suma de montos)
df_resumen = df.groupby('Resultado_Auditoria')['Monto'].sum().reset_index()

sns.barplot(
    data=df_resumen,
    x='Resultado_Auditoria',
    y='Monto',
    palette='Reds_r',
    order=df_resumen.sort_values('Monto', ascending=False)['Resultado_Auditoria'],
    hue='Resultado_Auditoria',
    legend=False,
    ax=axes[1]
)
axes[1].set_title("Dinero Total Comprometido ($)", fontsize=12, fontweight='bold')
axes[1].set_ylabel("Monto Total ($)")
axes[1].set_xlabel("Estado Detectado")
axes[1].tick_params(axis='x', rotation=45)

# Formato de dinero en el eje Y
axes[1].yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: '${:,.0f}'.format(x)))

plt.tight_layout()

#Guardamos la imagen
nombre_imagen = "grafico_auditoria.png"
plt.savefig(nombre_imagen)
print(f"✅ Imagen guardada: '{nombre_imagen}' (Lista para Github)")
plt.show()