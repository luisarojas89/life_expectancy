# ¿De qué depende cuánto vivimos?
### Dashboard interactivo de esperanza de vida (2000–2015)

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)]([url_streamlit](https://share.streamlit.io/) 

**Dashboard en producción:** [Explorar aplicación en Streamlit](https://lifeexpectancy-2015oms.streamlit.app/) 

---

## 1. Descripción del proyecto

¿Cómo se relacionan las condiciones de salud, educación y desarrollo económico con la esperanza de vida de una población?

Este proyecto busca responder esa pregunta mediante un análisis exploratorio de datos (EDA) y el desarrollo de un dashboard interactivo con Python y Streamlit. La aplicación transforma datos de indicadores internacionales de salud y desarrollo en información visual, comprensible y útil para la toma de decisiones.

El dashboard presenta los principales resultados del análisis realizado en el marco del curso *Programación para el análisis de datos*, de la Universidad Nacional Abierta y a Distancia (UNAD). Está dirigido tanto a usuarios con conocimientos técnicos como a personas sin formación estadística, por lo que combina visualizaciones interactivas, explicaciones en lenguaje sencillo y validación estadística.

### Fuente de información

Se utilizó el conjunto de datos [Life Expectancy (WHO)](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who), publicado por K. Rajarshi (2018) en Kaggle, que integra información del Observatorio Mundial de la Salud de la OMS y datos económicos de Naciones Unidas.

El conjunto contiene 2.938 registros de 193 países, correspondientes al periodo 2000–2015, e incluye la esperanza de vida y 19 indicadores relacionados con:

- Mortalidad y condiciones de salud.
- Cobertura de vacunación.
- Nutrición y desarrollo infantil.
- Gasto e inversión en salud.
- Escolaridad y educación.
- Indicadores económicos y demográficos.

La selección de este conjunto de datos responde a la relevancia de la esperanza de vida como indicador del bienestar y las condiciones de salud de una población. Además, su combinación de variables cuantitativas, categóricas y temporales permite identificar patrones, comparar grupos de países y evaluar diferencias mediante herramientas estadísticas.

## 2. Objetivo del análisis

Identificar y comunicar las principales relaciones entre la esperanza de vida y los indicadores de salud, educación y desarrollo de los países durante el periodo 2000–2015, utilizando técnicas de análisis exploratorio, visualización de datos y validación estadística.

**Pregunta central:** ¿Qué características presentan los países con mayor esperanza de vida y qué diferencias existen frente a aquellos con menor esperanza de vida?

## 3. Dashboard interactivo

La aplicación está organizada en secciones que permiten explorar los datos desde diferentes perspectivas.

### Hallazgos principales

Presenta una narrativa orientada a usuarios no técnicos, con los resultados más relevantes del análisis, su interpretación y posibles implicaciones para la toma de decisiones.

### Exploración de datos

Permite consultar indicadores descriptivos, comparar grupos de países, explorar registros individuales y descargar los datos filtrados en formato CSV.

### Visualizaciones

Incluye cinco tipos de representaciones gráficas:

- **Series temporales:** evolución de la esperanza de vida.
- **Diagramas de caja y bigotes:** distribución y dispersión entre grupos.
- **Gráficos de dispersión:** relaciones entre indicadores.
- **Diagramas de violín:** distribución de los datos por categoría.
- **Gráficos de barras agrupadas:** comparación de indicadores entre grupos.

### Acerca del análisis

Documenta las fuentes de información, el glosario de variables, las consideraciones sobre calidad de los datos y los detalles de autoría.

## 4. Funcionalidades principales

El dashboard incorpora las siguientes funcionalidades:

| Funcionalidad | Descripción |
|---|---|
| Filtros dinámicos | Selección múltiple del nivel de desarrollo, periodo de análisis y años promedio de escolaridad. |
| País destacado | Permite seleccionar un país para resaltar su evolución temporal. |
| Indicadores descriptivos | Consulta de registros, países, esperanza de vida promedio, desviación estándar y escolaridad. |
| Comparación de grupos | Análisis comparativo entre países desarrollados y en desarrollo. |
| Visualizaciones interactivas | Gráficos dinámicos que responden a los filtros seleccionados. |
| Exploración tabular | Consulta y filtrado de registros individuales. |
| Exportación de datos | Descarga de la información filtrada en formato CSV. |


## 5. Principales hallazgos del análisis exploratorio

El análisis permitió identificar cinco resultados relevantes:

**1. Existe una brecha de aproximadamente 12 años entre grupos de países.**

Los países desarrollados registran una esperanza de vida promedio de 79,2 años, frente a 67,1 años en los países en desarrollo. La diferencia es estadísticamente significativa según la prueba *t* de Welch (p < 0,001). El resultado también se mantiene al analizar exclusivamente los datos de 2015.

**2. La esperanza de vida ha mejorado, pero las desigualdades persisten.**

Entre 2000 y 2015, la esperanza de vida promedio aumentó de 66,8 a 71,6 años. Durante el mismo periodo, la diferencia entre los grupos de países disminuyó de 12,2 a 11,0 años, lo que evidencia una reducción gradual de la brecha, aunque todavía existen desigualdades importantes.

**3. La escolaridad presenta una asociación positiva con la esperanza de vida.**

Los países con menos de 9 años promedio de escolaridad registran una esperanza de vida aproximada de 58 años, mientras que aquellos con 15 años o más alcanzan aproximadamente 79 años. La correlación observada es de r = 0,75.

**4. La mortalidad adulta y el VIH/SIDA presentan asociaciones negativas relevantes.**

La mortalidad adulta registra una correlación de -0,70 con la esperanza de vida, mientras que la prevalencia del VIH/SIDA presenta una correlación de -0,56. Esto indica que los valores más altos de estos indicadores tienden a acompañarse de una menor esperanza de vida.

Los registros de menor esperanza de vida incluyen países como Sierra Leona, Malawi, Zambia y Haití (2010), cuyos contextos históricos y sanitarios requieren consideración al interpretar los resultados.


## 6. Tecnologías y herramientas utilizadas

| Tecnología | Aplicación en el proyecto |
|---|---|
| Python | Lenguaje principal para el procesamiento y análisis de datos. |
| Pandas | Limpieza, transformación y manipulación de datos. |
| NumPy | Operaciones y cálculos numéricos. |
| Matplotlib / Seaborn | Construcción de visualizaciones estadísticas. |
| SciPy | Aplicación de pruebas estadísticas. |
| Streamlit | Desarrollo y publicación del dashboard interactivo. |
| Git / GitHub | Control de versiones y gestión del repositorio. |

## 7. Estructura del repositorio

```text
├── app.py                    # Aplicación principal de Streamlit
├── requirements.txt          # Dependencias del proyecto
├── .streamlit/
│   └── config.toml           # Configuración visual de la aplicación
├── img/
│   ├── dashboard_hallazgos.png
│   └── dashboard_visualizaciones.png
└── README.md                 # Documentación del proyecto
```

## 8. Instalación y ejecución
1. Instalar los requisitos previos
- Python 3.10 o superior.
- Git.

2. Clonar el repositorio
Abre una terminal y ejecuta los siguientes comandos para descargar el proyecto y acceder a su carpeta:

```
git clone URL_DE_TU_REPOSITORIO.git
cd NOMBRE_DEL_REPOSITORIO
```

La URL se encuentra en la sección *Code*, *Local* y copias el HTTPS.

3. Instalar las dependencias
Con el entorno virtual activado, instala las librerías necesarias para ejecutar la aplicación:

```
pip install -r requirements.txt
```

4. Ejecutar la aplicación
Inicia la aplicación con Streamlit:

```
streamlit run app.py
```

5. Abrir aplicación
Una vez ejecutado el comando, Streamlit iniciará un servidor local y mostrará una dirección en la terminal. Abre la siguiente dirección en tu navegador: http://localhost:8501

## 9. Autoría

- **Estudiante:** Luisa Fernanda Yara Rojas
- **Curso:** Programación para el análisis de datos (203008069)
- **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
- **Fecha:** Diciembre de 2026

## 10. Referencias

Rajarshi, K. (2018). *Life expectancy (WHO)* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who

Streamlit Inc. (2026). *Streamlit documentation*. https://docs.streamlit.io

---
