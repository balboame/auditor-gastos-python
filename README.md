# 🕵️ Auditoría de Gastos Automatizada (Fraud Detection)

Este proyecto simula un entorno financiero donde se procesan cientos de rendiciones de gastos mensuales. Utilizando Python, automaticé la detección de anomalías que suelen pasar desapercibidas en revisiones manuales o muestrales.

## 💼 El Problema de Negocio
Las auditorías manuales en Excel tienen tres fallas graves:
1.  **Son lentas:** Revisar 5,000 filas toma horas.
2.  **Son propensas a error:** Es difícil detectar un duplicado visualmente o saber si una fecha cayó domingo.
3.  **Riesgo Financiero:** Un solo error de dedo (ej. $50,000 en vez de $50) puede desajustar el presupuesto mensual.

## 🛠️ Solución Técnica
Desarrollé un script en Python ("El Robot Auditor") que aplica reglas lógicas de negocio al 100% de los datos:
* **Regla 1:** Detectar duplicados exactos (mismo empleado, fecha y monto).
* **Regla 2:** Identificar gastos en días no laborales (Sábados/Domingos).
* **Regla 3:** Alertas de montos sospechosamente altos (Outliers).

## 📊 Impacto de la Solución
El script genera automáticamente un reporte de anomalías y visualiza el riesgo financiero.

![Gráfico de Auditoría](grafico_auditoria.png)

> **Insight:** Como muestra el gráfico derecho, **una sola anomalía** (Monto Excesivo) representaba más dinero en riesgo que la suma de todos los gastos legítimos, demostrando el valor de la auditoría automatizada total vs. muestreo.

## 🚀 Cómo ejecutarlo

### Instalación
```bash
pip install -r requirements.txt