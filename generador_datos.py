import pandas as pd
import random
from datetime import datetime, timedelta

print("🕵️ Generando archivo de gastos de anomaías...")

#Datos base
empleados = ['Juan Perez', 'Maria Gomez', 'Carlos Ruiz', 'Ana Torres', 'Luis Otero']
categorias = ['Taxi', ' Cena', 'Hotel', 'Vuelo', 'Insumos Oficina']

#1. Generamos 100 gastos "normales"
datos = []
for _ in range(100):
  fecha = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 30))
  datos.append({
      'Empleado': random.choice(empleados),
      'Fecha': fecha,
      'Categoria': random.choice(categorias),
      'Monto': round(random.uniform(10, 200), 2),
      'Comercio':'Comercio Genérico'
  })

# 2. INSERTAMOS LAS TRAMPAS (ANOMALÍAS)

# A. El Duplicado (Mismo monto, misma fecha, mismo todo)
gasto_duplicado = {
    'Empleado': 'Carlos Ruiz',
    'Fecha': datetime(2024, 1, 15),
    'Categoria': ' Cena',
    'Monto': 150.00,
    'Comercio': 'Restaurante El Estafador'
}
datos.append(gasto_duplicado)
datos.append(gasto_duplicado) # <--- ¡Duplicado aquí!

# B. El Gasto Exorbitante (Posible error de dedo o fraude)
datos.append({
    'Empleado': 'Ana Torres',
    'Fecha': datetime(2024, 1, 20),
    'Categoria': 'Taxi',
    'Monto': 50000.00, # <--- ¡50 mil dólares en un taxi!
    'Comercio': 'Taxi VIP'
})

# C. El Gasto en Fin de Semana (Domingo)
datos.append({
    'Empleado': 'Juan Perez',
    'Fecha': datetime(2024, 1, 21), # 21 de Enero de 2024 fue Domingo
    'Categoria': 'Insumos Oficina',
    'Monto': 300.00,
    'Comercio': 'BestBuy'
})

#Guardamos el Excel
df = pd.DataFrame(datos)
df.to_excel("gastos_mensuales.xlsx", index=False)
print("✅ Archivo 'gastos_mensuales.xlsx' creado exitosamente.")