# Blue Ocean — Financial Analytics Platform

Plataforma modular de análisis financiero en Python. Descarga, procesa y visualiza datos de múltiples mercados: acciones (Nasdaq, Merval), bonos soberanos argentinos, ADRs y criptomonedas.

---

## Módulos

### Performance
Análisis de rendimiento acumulado de activos en un período dado. Genera un ranking de los mejores performers con gráfico comparativo.

- Top criptomonedas por rendimiento (Binance)
- Top acciones Nasdaq por rendimiento
- Top acciones Merval
- Top ADRs argentinos en NYSE

### Ratios
Calcula y grafica el ratio histórico entre dos activos para identificar divergencias y oportunidades.

- GD30 / AL30 — bonos soberanos argentinos
- QQQ / SPY — tecnología vs mercado general USA

---

## Fuentes de datos

| Fuente | Datos |
|---|---|
| Nasdaq API | Acciones USA, ETFs, índices |
| Binance API | Criptomonedas |
| IOL (InvertirOnline) | Acciones Merval, bonos argentinos |
| BCRA API | Índice CER, datos macroeconómicos |

---

## Arquitectura

```
├── apps/
│   ├── performance/    # análisis de rendimiento acumulado
│   └── ratios/         # ratios entre activos
├── blackbox/
│   ├── sources/        # conectores a cada fuente de datos (Nasdaq, Binance, IOL, BCRA)
│   ├── ticker.py       # clase principal para obtener datos de un activo
│   └── chart.py        # generación de gráficos
└── lagoon/             # base de datos SQLite local
    ├── models/         # modelos ORM
    └── imports/        # importación de datos históricos (CER, USD)
```

**Lagoon** es la capa de persistencia local — almacena tickers, tipos de activo y datos históricos para evitar requests repetidas a las APIs.

---

## Stack

- Python 3.11+
- Pandas — manipulación de series temporales
- Matplotlib — visualización
- SQLite + SQLAlchemy — persistencia local
- Requests — integración con APIs financieras

---

## Cómo ejecutar

```bash
# clonar e instalar dependencias
git clone https://github.com/gabrielmare/blue_ocean
cd blue_ocean
pip install -r requirements.txt

# ejecutar análisis de performance
cd apps/performance
python _main.py

# ejecutar análisis de ratios
cd apps/ratios
python _main.py
```

Los gráficos se guardan en la carpeta `plots/` de cada módulo.

---

## Próximos pasos

- `w_relative_strength` — fuerza relativa entre activos
- `w_alerts` — sistema de alertas por condiciones de mercado
- `w_sentiment` — análisis de sentimiento de mercado
- API REST para exponer los análisis como endpoints
- Dashboard web para visualización interactiva
