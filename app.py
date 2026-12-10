# Dashboard interactivo sobre la esperanza de vida
# Utiliza Stramlit para crear el dashboard
# Github para el alojamiento del código

# Importación de las líbrerías
import kagglehub
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
from scipy import stats
from kagglehub import KaggleDatasetAdapter

# Cargar los datos
file_path= "Life Expectancy Data.csv"

df= kagglehub.load_dataset(
    KaggleDatasetAdapter.PANDAS,
    "kumarajarshi/life-expectancy-who",
    file_path,
)

# Limpiar espacios en los nombres de las columnas
df.columns= df.columns.str.strip()

# Variables
ORDEN_EDUCACION= ["Menos de 9 años","De 9 a 12 años","De 12 a 15 años","15 años o más"]
COLORES_ESTADOS= {"Desarrollado": "green", "En desarrollo": "orange"}
ORDEN_ESTADOS= ["Desarrollado", "En desarrollo"]

# Crear columna de nivel de desarrollo
df["Estado"]= df["Status"].replace({
    "Developed": "Desarrollado",
    "Developing": "En desarrollo"
})

# Crear grupos de escolaridad
df["Nivel educativo"]= pd.cut(
    df["Schooling"],
    bins=[0, 9, 12, 15, 25,np.inf],
    right=False,
    labels=ORDEN_EDUCACION
)

# Configuración de la página
st.set_page_config(
    page_title="Esperanza de vida a nivel mundial",
    page_icon="🌎",
    layout="wide"
)

st.title("¿De qué depende cuánto vivimos?")
st.markdown(
    "Esperanza de vida a nivel mundial entre los años 2000 y 2015 de 193 países. "
    "Este tablero resume qué condiciones de salud, educación y economía pueden influir en los países con mayor años de vida. "
    "Puede navegarlos a través de las pestañas y los filtros para explorar la información. "
)

# Creación de filtros
st.sidebar.title("Filtros")

# Periodo de tiempo
anio= st.sidebar.slider(
    "Seleccionar periodo",
    int(df["Year"].min()),
    int(df["Year"].max()),
    (int(df["Year"].min()), int(df["Year"].max())),
    key="anio"
)

# Estados
estados= st.sidebar.multiselect(
    "Nivel de desarrollo",
    ORDEN_ESTADOS,
    default=[],
    placeholder="Todos los estados",
    help="Deja el filtro vacío para ver todos los estados.",
    key='estados'
)

# País
paises= sorted(df["Country"].dropna().unique())
pais_seleccionado= st.sidebar.multiselect(
    "Seleccionar país",
    options=paises,
    default=[],
    placeholder="Todos los países",
    help="Deja el filtro vacío para ver todos los países.",
    key="paises"
)

# Aplicar filtros
df_filtrado= df[
    (df["Estado"].isin(estados)) &
    (df["Year"]>= anio[0]) &
    (df["Year"]<= anio[1]) &
    (df["Country"].isin(pais_seleccionado))
]


# Filtro de escolaridad
max_escolaridad = int(round(df["Schooling"].max()))
escolaridad = st.sidebar.slider(
    "Años de escolaridad promedio",
    min_value=0,
    max_value=max_escolaridad,
    value=(0, max_escolaridad),
    step=1,
    key="escolaridad"
)

# Función para limpiar los filtros
def limpiar_filtros():
    st.session_state.pop("anio", None)
    st.session_state.pop("estados", None)
    st.session_state.pop("paises", None)
    st.session_state.pop("escolaridad", None)


# Botón para restablecer los filtros
st.sidebar.button("Restablecer filtros", on_click=limpiar_filtros)

# Aplicar filtros
mascara = (
    df["Estado"].isin(estados) &
    (df["Year"] >= anio[0]) &
    (df["Year"] <= anio[1])
)

# Filtrar por país si se seleccionó 
if pais_seleccionado:
    mascara = mascara & df["Country"].isin(pais_seleccionado)

# Filtrar por escolaridad, conservando los valores vacíos
mascara = mascara & (
    df["Schooling"].isna() |
    df["Schooling"].round().between(escolaridad[0], escolaridad[1])
)

# Crear el DataFrame filtrado
df_filtrado = df[mascara]

# Creación de pestañas
tab1, tab2, tab3, tab4, tab5= st.tabs([
    "Hallazgos",
    "Exploración de datos",
    "Visualizaciones",
    "Validación estadística",
    "Acerca del análisis"
])

# Pestaña 1: Principales hallazgos

with tab1:

    st.info("Esta pestaña resumen las conclusiones con todos los datos disponibles."
            "No se modifica con los filtros de la barra lateral.",icon="ℹ️")

    st.subheader("Información analizada")
    st.markdown("Se revisó la información que la Organización Mundial de la" 
                "Salud reunió para 193 países entre los años 2000 y 2015:" 
                "casi 3.000 registros, cada uno con los datos de un país en un año." 
                "Para cada uno se conoce cuántos años vive en promedio una persona al nacer"
                "(la esperanza de vida) junto con datos de salud, como muertes de adultos,"
                "VIH/SIDA y vacunación, de educación y de economía.")

    st.subheader("Hallazgos principales")
    st.markdown("- Nacer en un país desarrollado significa vivir, en promedio, 12 años más."
                "En esos países se vive cerca de 79 años; en los países en desarrollo, cerca de 67.\n"
                "- La brecha se está cerrando, aunque despacio. En 15 años la esperanza de vida promedio subió de 67 a 72 años. "
                "Los países en desarrollo ganaron más tiempo de vida (5 años) que los desarrollados (4), así que la distancia entre ambos bajó de 12,2 a 11 años.\n"
                "- Donde la gente estudia más, también vive más. En los países donde la población estudia en promedio menos de 9 años, la esperanza de vida es de unos 58 años;" 
                "donde estudia 15 años o más, llega a 79. Son 21 años de diferencia. Esto no quiere decir que la educación, por sí sola, alargue la vida: los países con más educación" 
                "suelen tener también más ingresos, mejor alimentación y mejores servicios de salud, y todo eso influye a la vez."
                " - Las muertes de adultos jóvenes y el VIH/SIDA marcan las mayores caídas. Donde el VIH/SIDA es frecuente, la esperanza de vida promedio es de 53 años, frente a 73 donde es poco común.\n"
                " - Gastar más en salud, no garantiza vivir más. El porcentaje del presupuesto público dedicado a salud apenas se relaciona con la esperanza de vida.")


    tendencia= (df.groupby(["Year", "Estado"], as_index=False)["Life expectancy"].mean())

    # Ajustar total de columnas para la gráfica
    c1, c2= st.columns(2)

    # Creación de gráficos
    with c1:
        fig= px.line(
            tendencia,
            x="Year",
            y="Life expectancy",
            color="Estado",
            color_discrete_map=COLORES_ESTADOS,
            category_orders={"Estado": ORDEN_ESTADOS},
            markers=True,
            labels={
                "Year": "Año",
                "Life expectancy": "Esperanza de vida (años)",
                "Estado": "Nivel de desarrollo"
            },
            title="Evolución de la esperanza de vida según nivel de desarrollo"
        )

        fig.update_traces(hovertemplate="%{x}: %{y:.1f} años")
        fig.update_layout(legend=dict(orientation="h", y=-0.2),title_font_size=15)
        st.plotly_chart(fig, width="stretch")

    with c2:
        por_nivel= (df.dropna(subset=["Nivel educativo"]).groupby("Nivel educativo", as_index=False)["Life expectancy"].mean())

        fig= px.bar(
            por_nivel,
            x="Nivel educativo",
            y="Life expectancy",
            color="Nivel educativo",
            color_discrete_sequence=px.colors.sequential.Blues[2:],
            text=por_nivel["Life expectancy"].map(lambda v: f"{v:.1f} años"),
            labels={
                "Nivel educativo": "Nivel educativo",
                "Life expectancy": "Esperanza de vida (años)"
            },
            title="Esperanza de vida según nivel educativo"
        )

        fig.update_traces(textposition="outside",hovertemplate="%{x}: %{y:.1f} años")
        fig.update_layout(
            showlegend=False,
            yaxis_range=[0, 90],
            title_font_size=15)
        st.plotly_chart(fig, width="stretch")
            
    st.subheader("Recomendaciones")
    st.markdown("- Pensar educación y salud como una sola política. Los países que más viven combinan más años de estudio con mejores servicios;"
                "invertir solo en uno de los dos frentes difícilmente cierra la brecha.\n" 
                "- Priorizar las causas de muerte de adultos entre 15 y 60 años, en especial la"
                "prevención y el tratamiento del VIH donde todavía es frecuente.\n"
                "- Verificar los datos económicos antes de decidir. Se detectaron errores de registro en el PIB y la población")


# EDA: Exploración de los datos
with tab2:

    st.subheader("Resumen de la información ")

    # Promedio general
    promedio= df["Life expectancy"].mean()

    # Promedio por nivel de desarrollo
    desarrollados= df[df["Estado"]== "Desarrollado"]["Life expectancy"].mean()
    en_desarrollo= df[df["Estado"]== "En desarrollo"]["Life expectancy"].mean()

    # Promedio por escolaridad
    escolaridad_baja= df[df["Schooling"] < 9]["Life expectancy"].mean()
    escolaridad_alta= df[df["Schooling"] >= 15]["Life expectancy"].mean()

    # Calcular indicadores
    cantidad= len(df_filtrado)
    paises= df_filtrado["Country"].nunique()
    promedio= df_filtrado["Life expectancy"].mean()
    variacion= df_filtrado["Life expectancy"].std()
    maximo= df_filtrado["Life expectancy"].max()
    minimo= df_filtrado["Life expectancy"].min()

    c1, c2, c3, c4, c5= st.columns(5)

    c1.metric("Registros", cantidad, border=True, help= "Total de registros en un país por año")
    c2.metric("Países", paises, border=True)
    c3.metric("Vida promedio", f"{promedio:.1f} años", border=True, help= "Promedio de los registros seleccionados.")
    c4.metric("Variación típica", f"{variacion:.0f} años", border=True, help= "Cuánto se alejan los países del promedio.")
    c5.metric("Edad mínima", f"{minimo:.0f} años", border=True)

    st.markdown("**Comparación por nivel de desarrollo**")

    resumen= df_filtrado.groupby("Estado")["Life expectancy"].agg(["count", "mean","std","min", "max"]).reset_index()
    resumen.columns= [
        "Nivel de desarrollo",
        "Registros",
        "Promedio (Años)",
        "Variación típica (Años)",
        "Mínimo (Años)",
        "Máximo (Años)"
    ]

    st.dataframe(resumen, use_container_width=True)
    st.markdown("**Tabla de datos**")

    columnas= [
        "Country",
        "Year",
        "Estado",
        "Life expectancy",
        "Schooling",
        "Adult Mortality",
        "HIV/AIDS",
        "GDP",
        "Total expenditure"
    ]

    tabla= df_filtrado[columnas].copy()
    tabla= tabla.rename(columns={
        "Country": "País",
        "Year": "Año",
        "Estado": "Nivel de desarrollo",
        "Life expectancy": "Esperanza de vida (Años)",
        "Schooling": "Escolaridad promedio (Años)",
        "Adult Mortality": "Mortalidad adulta (por 1.000 personas)",
        "HIV/AIDS": "VIH/SIDA (por 1.000 personas)",
        "GDP": "PIB por habitante (USD)",
        "Total expenditure": "Gasto en salud (% del presupuesto)"
    }).sort_values(by=["Año", "País"], ascending=[True, True])

    st.dataframe(tabla, use_container_width=True)

    # Descargar información
    st.download_button("Descargar datos en CSV",tabla.to_csv(index=False).encode("utf-8-sig"),file_name="datos_esperanza_vida.csv",mime="text/csv")


# Visualizaciones
with tab3:
    datos= df_filtrado.groupby(["Year", "Estado"])["Life expectancy"].mean().reset_index()
    fig= px.line(
        datos,
        x="Year",
        y="Life expectancy",
        color="Estado",
        color_discrete_map=COLORES_ESTADOS,
        category_orders={"Estado": ORDEN_ESTADOS},
        labels={"Year": "Año", "Life expectancy": "Esperanza de vida (años)", "Estado": "Nivel de desarrollo"},
        markers=True,
        title="Evolución de la esperanza de vida según nivel de desarrollo"
    )

    st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)
    
    with c1:
        # Comparación entre grupos
        fig= px.box(
            df_filtrado,
            x="Estado",
            y="Life expectancy",
            color="Estado",
            color_discrete_map=COLORES_ESTADOS,
            category_orders={"Estado": ORDEN_ESTADOS},
            labels={"Estado": "Nivel de desarrollo", "Life expectancy": "Esperanza de vida (años)"},
            title="¿Qué tan diferente es la esperanza de vida entre países desarrollados y en desarrollo?"
        )

        st.plotly_chart(fig, use_container_width=True)
        
    with c2:
        # Escolaridad y esperanza de vida
        fig= px.scatter(
            df_filtrado,
            x="Schooling",
            y="Life expectancy",
            color="Estado",
            color_discrete_map=COLORES_ESTADOS,
            category_orders={"Estado": ORDEN_ESTADOS},
            title="¿Se relaciona la escolaridad con la esperanza de vida?"
        )

        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        # Distribución de esperanza de vida según educación
        vio = df_filtrado.dropna(subset=["Nivel educativo"])

        fig = px.violin(
            vio,
            x="Nivel educativo",
            y="Life expectancy",
            color="Nivel educativo",
            category_orders={"Nivel educativo": ORDEN_EDUCACION},
            color_discrete_sequence=px.colors.sequential.Blues[2:],
            box=True,
            points=False,
            labels={
                "Nivel educativo": "Años de escolaridad",
                "Life expectancy": "Esperanza de vida (años)"
            },
            title="¿Qué países viven más según su nivel de educación?"
        )

        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, width="stretch")
        st.caption("Las figuras más anchas indican dónde se concentra la mayor cantidad de países.")



    with c4:
        # Comparación entre educación y desarrollo
        barras = (df_filtrado.dropna(subset=["Nivel educativo"]).groupby(["Nivel educativo", "Estado"], as_index=False)
            .agg(promedio=("Life expectancy", "mean"),registros=("Life expectancy", "count")))

        fig = px.bar(
            barras,
            x="Nivel educativo",
            y="promedio",
            color="Estado",
            barmode="group",
            category_orders={
                "Nivel educativo":ORDEN_EDUCACION,
                "Estado": ["Desarrollado", "En desarrollo"]
            },
            color_discrete_map=COLORES_ESTADOS,
            hover_data={"registros": True},
            labels={
                "Nivel educativo": "Años de escolaridad",
                "promedio": "Esperanza de vida (años)",
                "Estado": "Nivel de desarrollo",
                "registros": "Cantidad de registros"
            },
            title="¿Cómo influye la educación según el desarrollo del país?"
        )

        fig.update_layout(legend=dict(orientation="h", y=-0.25),yaxis_range=[0, 90])
        st.plotly_chart(fig, width="stretch")
    
    

# Validación estadística
with tab4:

    st.subheader("¿La diferencia en la esperanza de vida entre países desarrollados y en desarrollo es real o podría ser casualidad?")

    grupo1= df_filtrado[df_filtrado["Estado"]== "Desarrollado"]["Life expectancy"].dropna()
    grupo2= df_filtrado[df_filtrado["Estado"]== "En desarrollo"]["Life expectancy"].dropna()

    if len(grupo1)< 2 or len(grupo2)< 2:
        st.warning("Se necesitan datos de ambos grupos para realizar "
                    "la prueba estadística. Seleccione ambos niveles de desarrollo en el filtro.")
    else:
        # Calcular promedios
        promedio1= grupo1.mean()
        promedio2= grupo2.mean()
        diferencia= promedio1 - promedio2

        # Aplicar prueba t de Welch
        t, p= stats.ttest_ind(grupo1,grupo2,equal_var=False)

        c1, c2, c3= st.columns(3)

        c1.metric("Países desarrollados",f"{promedio1:.1f} años",border= True)
        c2.metric("Países en desarrollo",f"{promedio2:.1f} años",border= True)
        c3.metric("Diferencia",f"{abs(diferencia):.1f} años",border= True)
        
        mayor= "desarrollados" if diferencia > 0 else "en desarrollo"
        if p<0.05:
            st.success(
                f"**La diferencia entre los dos grupos es estadísticamente significativa.** "
                f"En los datos seleccionados, las personas de los países {mayor} "
                f"viven en promedio {abs(diferencia):.1f} años más. "
                f"Esto significa que es muy poco probable que esta diferencia "
                f"se deba únicamente al azar."
            )

        else:
            st.warning(
                f"**La diferencia entre los grupos no es concluyente.** "
                f"Aunque se observa una distancia de {abs(diferencia):.1f} años, "
                "no hay suficiente información para asegurar que esta diferencia "
                "sea consistente. Puedes ampliar la selección de países o años "
                "para obtener una comparación más completa."
            )

        with st.expander("Análisis estadístico detallado (Información técnica)"):
            levene= stats.levene(grupo1,grupo2)
            st.markdown(
                "- Prueba: t de Welch para muestras independientes\n"
                f"- Nivel de significancia del 5% (alpha= 0.05).\n"
                f"- H0: La esperanza de vida promedio es igual en ambos grupos.\n"
                f"- H1: La esperanza de vida promedio es diferente en ambos grupos.\n"
                f"\n**Resultados de la prueba** \n"
                f"- Con los filtros actuals: n={len(grupo1)} para países desarrollados y n={len(grupo2)} para países en desarrollo.\n"
                f"- Estadístico t = {t:.2f}\n"
                f"- Prueba de Levene: p = {levene.pvalue:.2e}\n"
            )

# Resumen del análisis
with tab5:

    st.subheader("Descripción")
    st.write("El presente trabajo se ubica en el campo de la salud pública y el desarrollo." 
            "Analiza el conjunto de datos Life Expectancy (WHO), publicado por Rajarshi (2018)" 
            "en la plataforma Kaggle a partir de la informació de la Organización Mundial de la Salud." 
            "El dataset contiene 2.938 registros país-año de 193 países entre 2000 y 2015," 
            "con 22 variables: esperanza de vida, mortalidad adulta e infantil," 
            "coberturas de vacunación (hepatitis B, polio y difteria), prevalencia de VIH," 
            "indicadores nutricionales, gasto en salud, años de escolaridad, producto interno bruto (PIB) per cápita,"
            "población y el estado de desarrollo de cada país. Este conjunto de datos fue seleccionado porque combina" 
            "variables numéricas continuas y de conteo, una variable categórica, una dimensión temporal de dieciséis años."
            "Esto permite aplicar un análisis completo de técnicas de exploración de datos como estadística descriptiva," 
            "análisis de correlación, detección de valores atípicos, pruebas de hipótesis, transformación de variables"
            "y creación de gráficos.")
    

    st.subheader("Fuente de información")
    st.markdown(
        "Life Expectancy (WHO), publicado por K. Rajarshi (2018) en Kaggle, con información del Observatorio Mundial" 
        "de la Salud de la OMS y datos económicos de Naciones Unidas.")
    
    st.markdown("[Consultar dataset en Kaggle](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who)")
    
    st.subheader("Herramientas utilizadas")
    st.write("- Python")
    st.write("- Pandas")
    st.write("- NumPy")
    st.write("- Plotly")
    st.write("- Streamlit")
    st.write("- SciPy")
    st.write("- KaggleHub")

    st.subheader("Metodología")

    st.write(
        "Este tablero comunica el análisis exploratorio de datos (EDA) realizado en la Tarea 3: "
        "estadística descriptiva, correlaciones, detección de casos atípicos, una prueba t de Welch"
        "y visualizaciones. Se construyó en Python con Streamlit, pandas, SciPy y Plotly."
    )

    st.subheader("Autoría")

    st.markdown("**Luisa Fernanda Yara Rojas**")
    st.markdown("Programación para el análisis de datos")
    st.write("Universidad Nacional Abierta y a Distancia - UNAD")
    st.markdown("Código fuente: https://github.com/luisarojas89/life_expectancy")
    

