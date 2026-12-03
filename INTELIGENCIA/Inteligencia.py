import os
import re
import sys
import tkinter as tk
from tkinter import ttk
import webbrowser
from PIL import Image, ImageTk

# ==========================================
# RUTAS DE ARCHIVOS (Compatible con PyInstaller --onefile)
# ==========================================
if getattr(sys, "frozen", False):
    # Ejecutándose como .exe empaquetado (PyInstaller)
    DIRECTORIO_BASE = sys._MEIPASS
else:
    # Ejecutándose como script .py normal
    DIRECTORIO_BASE = os.path.dirname(os.path.abspath(__file__))

CARPETA_IMAGENES = os.path.join(DIRECTORIO_BASE, "imagen")

IMAGEN_SISTEMA_INTELIGENTE = os.path.join(CARPETA_IMAGENES, "sistema_inteligente.jpg")
IMAGEN_MAPA_SISTEMA_INTELIGENTE = os.path.join(CARPETA_IMAGENES, "mapa_sistema_inteligente.jpg")
IMAGEN_ALGORITMO_BUSQUEDA = os.path.join(CARPETA_IMAGENES, "algoritmo_busqueda.png")


IMAGENES_CLASIFICACION = [
    ("IA Débil (SEON)", os.path.join(CARPETA_IMAGENES, "debil.jpg")),
    ("IA Fuerte (Cerradura Inteligente)", os.path.join(CARPETA_IMAGENES, "fuerte.jpg")),
    ("IA Superinteligente (Skynet)", os.path.join(CARPETA_IMAGENES, "super.jpg"))
]

# ==========================================
# DATOS DE LA APLICACIÓN (GLOSARIO COMPLETO RESTAURADO)
# ==========================================
GLOSARIO = {
    "INTELIGENCIA ARTIFICIAL GENERATIVA": (
        "Razonamiento automático para percibir, clasificar o predecir a la de "
        "producir una imagen, un texto o, en general, un contenido. Esa generación "
        "no la hace desde la inteligencia innata, que obviamente no tiene, sino, como "
        "decía, después de aprender las características."
    ),
    "Aprendizaje supervisado": (
        "La arquitectura aprende los valores correctos de los parámetros del modelo "
        "con la guía (humana o automática) de saber cuál es la respuesta correcta (sea "
        "en un problema de clasificación, de predicción, o en cualquier otro). Esto implica "
        "tener clasificados previa y correctamente los datos y tener 'anotadas' previamente "
        "las respuestas."
    ),
    "GAN (Generative Adversarial Networks)": (
        "Las GAN son redes neuronales no supervisadas, pero basadas en un auto-entrenamiento "
        "supervisado, especialmente indicadas para la Inteligencia Artificial Generativa. "
        "Arquitecturalmente constan de un generador (una red neuronal que genera instancias "
        "a partir de lo que va aprendiendo en el dominio) y un discriminador, que trata de "
        "valorar, sin otro conocimiento, si la instancia que se le presenta es un ejemplar real "
        "extraído del mundo real o es un ejemplar simulado producido por el generador."
    ),
    "Aprendizaje por Transferencia": (
        "Se refiere a la posibilidad de utilizar, al menos como punto de partida, un modelo "
        "entrenado en una tarea para realizar otra, lo que es especialmente valioso cuando se "
        "dispone de pocos datos o pocos recursos para entrenar el modelo de interés propio."
    ),
    "Aprendizaje automático (Machine Learning)": (
        "Se trata de un aspecto de la informática en el que los ordenadores o las máquinas "
        "tienen la capacidad de aprender sin estar programados para ello. Un resultado "
        "típico serían las sugerencias o predicciones en una situación particular."
    ),
    "Aprendizaje profundo (Deep Learning)": (
        "Se trata de un subcampo del aprendizaje automático que se utiliza para resolver "
        "problemas muy complejos y que normalmente implican grandes cantidades de datos."
    ),
    "Agente de IA": (
        "Es un programa de IA autónomo, puede realizar tareas y lograr objetivos en nombre "
        "de un usuario u otro sistema sin intervención humana, diseñando su propio flujo "
        "de trabajo y utilizando las herramientas disponibles (otras aplicaciones o servicios)."
    ),
    "Embeddings (Incrustaciones)": (
        "Representaciones numéricas vectoriales de datos (palabras, frases o imágenes) "
        "que capturan sus relaciones semánticas y proximidad conceptual en un espacio de alta dimensión."
    ),
    "Modelo de Lenguaje Grande (LLM)": (
        "Modelo de inteligencia artificial entrenado con volúmenes masivos de texto para "
        "identificar patrones lingüísticos complejos y generar respuestas coherentes."
    ),
    "Modelo Multimodal": (
        "Sistema de IA capaz de procesar, integrar y razonar simultáneamente con múltiples "
        "tipos de datos de entrada, como texto, imágenes, audio y video."
    ),
    "Deriva de Datos (Data Drift)": (
        "Cambio imprevisto en la distribución estadística de los datos de producción en "
        "comparación con los datos originales de entrenamiento, lo que degrada el rendimiento del modelo."
    ),
    "Zero-Shot Learning (Aprendizaje Cero)": (
        "Capacidad de un modelo para resolver una tarea para la cual no recibió ejemplos "
        "previos ni entrenamiento específico."
    ),
    "Generación Aumentada por Recuperación (RAG)": (
        "Técnica que combina una base de datos externa con un modelo generativo para buscar "
        "información verificada antes de redactar una respuesta."
    ),
    "Interfaz de Programación de Aplicaciones (API)": (
        "Conjunto de protocolos que permite a distintas aplicaciones de software interactuar "
        "directamente con servicios y modelos de IA."
    ),
    "Prompt Engineering": (
        "Disciplina orientada a diseñar, estructurar y refinar las instrucciones de entrada "
        "para optimizar la precisión y utilidad de los modelos generativos."
    ),
    "Token": (
        "Unidad básica fragmentada de texto (palabra, subpalabra o carácter) en la que se "
        "descomponen los datos para su procesamiento computacional."
    ),
    "Acelerador de IA (AI Accelerator)": (
        "Hardware especializado (como unidades de procesamiento gráfico o circuitos integrados "
        "específicos) diseñado para optimizar el rendimiento de cargas de trabajo de aprendizaje profundo."
    ),
    "PCA (Análisis de Componentes Principales)": (
        "Técnica estadística de reducción de dimensionalidad que transforma un conjunto de "
        "variables correlacionadas en un conjunto menor de variables ortogonales."
    ),
    "Función de Pérdida (Loss Function)": (
        "Métrica matemática fundamental que evalúa el grado de error entre las predicciones "
        "arrojadas por un modelo y los valores reales esperados durante el entrenamiento."
    ),
    "Procesamiento del Lenguaje Natural (PLN)": (
        "Campo de la inteligencia artificial centrado en dotar a los ordenadores de la capacidad "
        "de comprender, interpretar, manipular y generar lenguaje humano en formatos escritos o hablados."
    ),
    "Sistema Inteligente": (
        "Un sistema inteligente es una arquitectura integrada capaz de recopilar datos de diversas fuentes (como sensores, bases de datos o la interacción del usuario), procesarlos y limpiarlos para ser analizados mediante componentes de Inteligencia Artificial (tales como modelos de aprendizaje automático, procesamiento de lenguaje natural y redes neuronales).   A partir de este procesamiento central, el sistema genera insights, toma decisiones predictivas y ejecuta acciones automáticas ya sea activando sistemas físicos, enviando alertas o alimentando aplicaciones de usuario mientras monitorea su rendimiento y retroalimenta sus propios modelos de forma continua para aprender y optimizarse con el tiempo. "
    ),
    "Algoritmo": (
        "Un algoritmo es un conjunto ordenado y finito de instrucciones o reglas bien definidas "
        "que se siguen paso a paso para resolver un problema, realizar un cálculo o cumplir una "
        "tarea específica."
    ),
    "Algoritmo de Búsqueda": (
        "Es el conjunto de reglas y procesos que los motores de búsqueda, como Google, utilizan "
        "para determinar qué páginas mostrar y en qué orden cuando un usuario realiza una "
        "consulta. No solo analiza palabras clave: tiene en cuenta la relevancia, autoridad, "
        "calidad del contenido, experiencia del usuario y otros factores.\n\n"
        "Elementos que intervienen en un algoritmo de búsqueda:\n"
        "• Colección de datos: el espacio estructurado (como una lista, arreglo, matriz, árbol "
        "o grafo) que contiene la información.\n"
        "• Llave de búsqueda (Key): el valor, palabra, código o identificador exacto que se "
        "desea encontrar (por ejemplo, un número de ID o un nombre).\n"
        "• Mecanismo de comparación: la función lógica que revisa si el elemento actual en la "
        "estructura coincide con la llave buscada.\n"
        "• Estrategia o regla de exploración: el plan de pasos para avanzar por los datos, que "
        "puede ser secuencial, por división, o guiado por heurísticas (en inteligencia "
        "artificial).\n"
        "• Condición de parada y salida: el criterio que detiene el algoritmo, ya sea porque "
        "encontró el elemento, recorrió todo sin éxito, o alcanzó un límite de tiempo/costo. "
        "En IA, esto también incluye estados, acciones, objetivos y costos de ruta.\n\n"
        "Ejemplo práctico — Buscar el perfil en un servidor:\n"
        "Tú escribes en la barra de búsqueda un nombre de usuario.\n"
        "1. Cálculo del Hash: el algoritmo toma el texto del usuario y lo pasa por una función "
        "matemática. Esta función traduce el texto en un código numérico único o dirección de "
        "memoria (por ejemplo, el índice 4512).\n"
        "2. Acceso directo: el algoritmo no busca en toda la base de datos; salta directamente "
        "a la \"caja\" o posición de memoria número 4512.\n"
        "3. Identificación del elemento: el sistema abre esa caja y verifica los datos, "
        "comparando si el registro ahí guardado corresponde al nombre de usuario buscado."
    ),
    "Clasificación de Algoritmos de Búsqueda": (
        "Los algoritmos de búsqueda se clasifican principalmente según su funcionamiento en "
        "estructuras lineales, en el ámbito de la inteligencia artificial o de acuerdo con el "
        "tipo de memoria utilizada:\n\n"
        "• Búsqueda no informada (o ciega): no conoce información sobre el espacio de búsqueda. "
        "Resuelve de forma sistemática basándose en la estructura existente, sin orientación ni "
        "conocimiento específico del dominio. Los tres tipos más comunes son la búsqueda en "
        "amplitud (BFS), la búsqueda en profundidad (DFS) y la búsqueda de costo uniforme (UCS).\n\n"
        "• Búsqueda informada (o heurística): utiliza información adicional y conocimiento de un "
        "dominio específico para guiar sus búsquedas. A diferencia de las no informadas, emplea "
        "heurísticas (reglas generales y estimaciones) para priorizar rutas y evitar "
        "exploraciones innecesarias.\n\n"
        "• Búsqueda local (Local Search): a diferencia de BFS o DFS, opera sobre un único estado "
        "actual y se mueve por los estados vecinos para encontrar una solución óptima "
        "(maximizar o minimizar una función objetivo). Ideal para problemas de optimización "
        "donde el camino no importa, solo el estado final.\n\n"
        "• Búsqueda adversaria (Teoría de Juegos): se utiliza en entornos de múltiples agentes "
        "con intereses competitivos o conflictivos (como ajedrez, damas o tres en raya). El "
        "algoritmo debe anticiparse a los movimientos de un oponente racional.\n\n"
        "• Búsqueda estocástica y metaheurística: explora un \"espacio de soluciones\" "
        "gigantesco buscando la configuración óptima de parámetros, en lugar de un dato "
        "específico. Se aplica directamente en el entrenamiento de modelos de machine "
        "learning, como clasificadores de reconocimiento facial o inspección visual, donde el "
        "algoritmo busca iterativamente reducir el margen de error.\n\n"
        "• Búsqueda bidireccional: algoritmo puro de la teoría de grafos que busca el camino más "
        "corto entre dos puntos navegando la estructura de nodos desde ambos extremos "
        "simultáneamente. Es la base del enrutamiento de redes avanzadas (similar a protocolos "
        "como OSPF) y también se usa para el pathfinding de entidades en entornos "
        "tridimensionales."
    )
}

# Términos del glosario que además muestran una o varias imágenes debajo de la definición.
# Cada término puede tener una sola imagen (ruta) o varias (lista de rutas, en orden).
GLOSARIO_IMAGENES = {
    "Sistema Inteligente": [IMAGEN_SISTEMA_INTELIGENTE, IMAGEN_MAPA_SISTEMA_INTELIGENTE],
    "Clasificación de Algoritmos de Búsqueda": [IMAGEN_ALGORITMO_BUSQUEDA],
}

AREAS_CONOCIMIENTO = {
    "Filosofía": (
        "Aristóteles (300 a.C.) describe de forma estructurada la forma como el ser humano "
        "produce conclusiones racionales a partir de un grupo de premisas (silogismos)."
    ),
    "Matemáticas": (
        "Razonamiento con algoritmos. El cálculo brindó las herramientas que nos permiten "
        "la modelación de diferentes tipos de fenómenos."
    ),
    "Psicología": (
        "Refuerza la idea de que los humanos y otros animales pueden ser considerados como "
        "máquinas para el procesamiento de información; psicólogos como Piaget y Craik "
        "definieron teorías como el conductismo y la psicología cognitiva."
    ),
    "Computación": (
        "Las teorías de la IA encuentran un medio para su implementación de artefactos y "
        "modelado cognitivo a través de las computadoras."
    ),
    "Lingüística": (
        "Aporta un área híbrida conocida como lingüística computacional o procesamiento "
        "del lenguaje natural."
    ),
    "Economía": (
        "Área experta en la toma de decisiones, debido a que éstas implican la pérdida o "
        "ganancia de rendimiento (Teoría de la decisión —que combina la Teoría de la "
        "Probabilidad y la Teoría de la utilidad—, Teoría de juegos —para pequeñas "
        "economías—, Procesos de decisión de Markov —para procesos secuenciales—, entre otras)."
    ),
    "Neurociencia": (
        "Ha contribuido a la IA con los conocimientos recabados hasta la fecha sobre la "
        "forma como el cerebro procesa la información."
    )
}

# ==========================================
# ENSAYO: ÉTICA Y ASPECTOS SOCIALES DE LA IA
# Tipos de bloque:
#   ("p", texto)            -> párrafo
#   ("h", texto)            -> subtítulo
#   ("b", negrita, resto)   -> viñeta con encabezado en negrita
#   ("sub", negrita, resto) -> sub-viñeta
#   ("def", término, texto) -> definición
#   ("ref", texto)          -> referencia bibliográfica (las URL son clicables)
# ==========================================
ETICA_AUTOR = "Ensayo por Pérez López Alfredo  ·  Universidad Tecnológica de Puebla  ·  Maestra: Mather Xochitl Mendoza Piscil"

ETICA_IA = [
    ("Introducción", [
        ("p", "La ética en la inteligencia artificial (IA) se ha convertido en uno de los debates más urgentes y trascendentales de nuestra era digital. A medida que los sistemas automatizados y los modelos de aprendizaje profundo dejan de ser herramientas experimentales para integrarse profundamente en decisiones críticas de la sociedad como la salud, la justicia penal, las contrataciones laborales y la seguridad financiera, surge una necesidad imperativa: garantizar que el desarrollo tecnológico no solo sea eficiente, sino también justo, transparente y profundamente humano."),
        ("p", "Históricamente, la innovación tecnológica ha corrido a un ritmo mucho más acelerado que los marcos normativos que la regulan. Esto ha dejado al descubierto que la IA no es un ente neutral; por el contrario, los algoritmos heredan, amplifican y perpetúan los sesgos, prejuicios y desigualdades presentes en los datos históricos con los que son entrenados. Por ello, la ética en la IA no busca frenar el progreso tecnológico, sino establecer salvaguardas fundamentales que protejan los derechos humanos, la privacidad individual y la dignidad de las personas."),
        ("p", "Esta disciplina se sostiene sobre pilares esenciales que buscan guiar el diseño y uso de los algoritmos. Entre ellos destaca la transparencia y explicabilidad, entendida como la capacidad de comprender cómo un sistema toma una decisión para evitar el problema de la caja negra. Asimismo, la equidad y la no discriminación exigen la mitigación activa de sesgos para asegurar un trato igualitario sin importar género, raza o condición socioeconómica. A esto se suman la responsabilidad y rendición de cuentas, que definen quién asume las consecuencias cuando un sistema autónomo falla, y la privacidad y gobernanza de datos, enfocadas en el manejo seguro y con consentimiento de la información personal."),
        ("p", "En definitiva, reflexionar sobre la ética en la inteligencia artificial implica asumir que el futuro de la tecnología no depende únicamente de lo que podemos construir técnicamente, sino de lo que debemos construir moralmente para garantizar una sociedad más justa, equitativa e inclusiva."),
    ]),

    ("¿Qué es la ética de la IA?", [
        ("p", "La ética es un conjunto de principios morales que nos ayudan a discernir entre el bien y el mal. La ética de la IA es un campo multidisciplinario que estudia cómo optimizar el impacto beneficioso de la inteligencia artificial (IA) mientras se reducen los riesgos y los resultados adversos."),
        ("p", "La relación entre la ética y la inteligencia artificial (IA) es un campo en rápida evolución que aborda las profundas implicaciones de las tecnologías de IA en la sociedad, los derechos humanos y los principios morales. A medida que los sistemas de IA se integran cada vez más en la vida cotidiana, desde la atención médica hasta la aplicación de la ley, los desafíos éticos que presentan, incluidos los problemas de sesgo, privacidad, responsabilidad y transparencia, han atraído una atención significativa entre académicos, legisladores y líderes de la industria."),
        ("p", "La urgencia de estas discusiones surge de la naturaleza de doble uso de la IA, donde las tecnologías diseñadas para fines beneficiosos también pueden ser mal utilizadas, lo que lleva a consecuencias perjudiciales. Los patrones históricos en el desarrollo tecnológico a menudo revelan un enfoque reactivo a las consideraciones éticas, con muchos problemas recibiendo atención solo después de que han ocurrido consecuencias negativas. Esta tendencia subraya la necesidad de una ética proactiva que informe el diseño, desarrollo y despliegue de los sistemas de IA desde su inicio."),
    ]),

    ("Términos y definiciones", [
        ("p", "Como una intersección de ética y alta tecnología, las conversaciones sobre la ética de la IA a menudo usan vocabulario de ambos campos. Comprender este vocabulario es importante para poder discutir la ética de la IA:"),
        ("def", "IA", "la capacidad de una máquina para realizar funciones cognitivas que asociamos con la mente humana, tales como percibir, razonar, aprender y resolver problemas. Existen dos tipos principales de sistemas de IA, y algunos sistemas son una combinación de ambos:"),
        ("sub", "IA basada en reglas (IA experta): ", "se comporta de acuerdo con un conjunto de reglas completamente definidas creadas por expertos humanos. Por ejemplo, muchas plataformas de e-commerce usan IA basada en reglas para brindar recomendaciones de productos."),
        ("sub", "IA basada en aprendizaje: ", "resuelve problemas y adapta su funcionalidad por sí misma, en función de su conjunto de datos iniciales de configuración y capacitación diseñado por humanos. Las herramientas de IA generativa son ejemplos de IA basada en aprendizaje."),
        ("def", "Ética de la IA", "un conjunto de valores, principios y técnicas que emplean estándares de lo correcto e incorrecto ampliamente aceptados para guiar la conducta moral en el desarrollo, implementación, uso y venta de tecnologías de IA."),
        ("def", "Modelo de IA", "un marco matemático creado por personas y entrenado en datos que permite a los sistemas de IA realizar ciertas tareas identificando patrones, tomando decisiones y proyectando resultados. Los usos comunes incluyen el reconocimiento de imágenes y la traducción de idiomas, entre muchos otros."),
        ("def", "Sistema de IA", "una estructura compleja de algoritmos y modelos diseñados para imitar el razonamiento humano y realizar tareas de forma autónoma."),
        ("def", "Autonomía", "la capacidad de las personas para actuar de forma independiente y tomar decisiones libres."),
        ("def", "Sesgo", "una inclinación o prejuicio a favor o en contra de una persona o grupo, especialmente de una manera considerada injusta. Los sesgos en los datos de entrenamiento, tales como la representación insuficiente o excesiva de datos pertenecientes a un grupo determinado, pueden hacer que la IA actúe de manera sesgada."),
        ("def", "Explicabilidad", "la capacidad de responder a la pregunta «¿Qué hizo la máquina para alcanzar su resultado?». Se refiere al contexto tecnológico del sistema de IA, por ejemplo su mecánica, reglas y algoritmos, y datos de entrenamiento."),
        ("def", "Equidad", "trato o conducta imparcial y justa sin favoritismo o discriminación injustos."),
        ("def", "Interpretabilidad", "la capacidad de las personas de comprender el contexto de la vida real y el impacto de los resultados de un sistema de IA, como cuando la IA se usa para ayudar a tomar una decisión sobre la aprobación o el rechazo de una solicitud de préstamo."),
        ("def", "Modelo de lenguaje grande (LLM)", "un tipo de machine learning que se usa a menudo en tareas de reconocimiento y generación de texto."),
        ("def", "Machine learning", "un subconjunto de IA que brinda a los sistemas la capacidad de aprender automáticamente, mejorar a partir de la experiencia y adaptarse a nuevos datos sin ser programado explícitamente para hacerlo."),
        ("def", "Normativa", "un contexto clave de ética práctica que se ocupa de lo que las personas e instituciones «deberían» hacer en situaciones particulares."),
        ("def", "Transparencia", "en relación con la explicabilidad, es la capacidad de justificar cómo y por qué se desarrolla, implementa y usa un sistema de IA, y de hacer que esa información sea visible y comprensible para las personas."),
    ]),

    ("Roles de las personas", [
        ("h", "Los diferentes roles de las diferentes personas en la ética de la IA"),
        ("b", "Los desarrolladores e investigadores ", "juegan un rol crucial en la creación de sistemas de IA que priorizan la agencia y supervisión humanas, abordan sesgo y discriminación, y son transparentes y explicables."),
        ("b", "Los responsables políticos y los reguladores ", "establecen leyes y regulaciones que rigen el uso ético de la IA y protegen los derechos de las personas."),
        ("b", "Los líderes de negocio y de la industria ", "se aseguran de que sus organizaciones adopten principios éticos en el uso de la IA de maneras que contribuyan positivamente a la sociedad."),
        ("b", "Las organizaciones de la sociedad civil ", "abogan por el uso ético de la IA, desempeñan un papel en la supervisión y brindan apoyo a las comunidades afectadas."),
        ("b", "Las instituciones académicas ", "contribuyen a través de educación, investigación y desarrollo de directrices éticas."),
        ("b", "Los usuarios finales y los afectados, ", "como consumidores y ciudadanos, tienen un interés en garantizar que los sistemas de IA sean explicables, interpretables, justos, transparentes y beneficiosos para la sociedad."),
    ]),

    ("Principios éticos", [
        ("p", "Los marcos éticos en el contexto de la inteligencia artificial (IA) son críticos para guiar el diseño, desarrollo y despliegue de sistemas de IA. Estos marcos se basan en filosofías éticas establecidas y son esenciales para abordar las complejidades y desafíos que plantean las tecnologías de IA."),
        ("p", "La aplicación de principios éticos fundamentales, como el impacto, la justicia y la autonomía, la beneficencia, la no maleficencia, la privacidad, la transparencia y la responsabilidad, se ha propuesto para guiar las discusiones en torno a las implicaciones éticas de la IA. Estos principios se alinean bien con los utilizados en la bioética, que comparte similitudes con la ética digital al abordar nuevas formas de agentes y entornos. Esta convergencia destaca la necesidad de incorporar consideraciones éticas desde el principio en el proceso de diseño para asegurar que los sistemas de IA beneficien a la sociedad mientras preservan los derechos individuales:"),
        ("h", "Enfoque Basado en Principios"),
        ("p", "Un enfoque basado en principios para la ética en la IA enfatiza la importancia de la adaptabilidad y la capacidad de respuesta. Por ejemplo, las partes interesadas deben hacer que los conocimientos sean accesibles para aquellos afectados por los procesos de toma de decisiones de la IA y estar preparados para revisar las consideraciones éticas a medida que los contextos evolucionan, como a través de nuevas regulaciones o comentarios de los usuarios. Este enfoque dinámico fomenta una cultura de responsabilidad y asegura una alineación continua con los estándares éticos."),
        ("h", "Responsabilidad a lo Largo del Ciclo de Vida"),
        ("p", "Para operacionalizar eficazmente las consideraciones éticas, se aboga por una visión del ciclo de vida de la responsabilidad. Esta perspectiva requiere la integración de normas éticas desde la etapa inicial de ideación hasta la implementación posterior al mercado, abarcando auditorías éticas regulares y el establecimiento de mecanismos para monitorear la adherencia a estos principios. Al incorporar la ética en los procesos organizacionales estándar, los desarrolladores pueden asegurar que la responsabilidad no sea simplemente un ejercicio de cumplimiento, sino un aspecto fundamental de la IA confiable."),
        ("h", "Ética por Diseño"),
        ("p", "Construir sistemas de IA con consideraciones éticas desde el principio es crucial. La ética proactiva puede prevenir posibles escollos al asegurar que los problemas éticos se aborden durante la fase de diseño en lugar de como una reflexión posterior. Esto incluye buscar activamente comentarios de los usuarios para identificar y rectificar sesgos o deficiencias que puedan surgir durante el desarrollo."),
        ("h", "Enfoques Mixtos"),
        ("p", "Diversas teorías éticas, incluyendo el utilitarismo y la deontología, informan la creación de marcos éticos para la IA. Los enfoques mixtos que incorporan estudios empíricos para reflejar las decisiones morales humanas pueden mejorar estos marcos, aunque se debe tener cuidado para evitar conclusiones engañosas. Al comprender la posición moral de las máquinas y sus capacidades relacionales, los desarrolladores pueden navegar mejor el panorama ético de la IA."),
    ]),

    ("Problemas éticos clave", [
        ("p", "El rápido avance de la inteligencia artificial (IA) ha puesto de relieve una serie de problemas éticos que son críticos para su despliegue responsable. A medida que los sistemas de IA se vuelven cada vez más autónomos e integrados en varios sectores, surgen varias preocupaciones éticas clave, incluyendo el sesgo y la equidad, la privacidad, la responsabilidad y la transparencia:"),
        ("h", "Sesgo y Equidad"),
        ("p", "Los sistemas de IA pueden heredar, al igual que los humanos en el proceso de su educación, y amplificar involuntariamente los sesgos presentes en sus datos de entrenamiento, lo que lleva a resultados discriminatorios en aplicaciones como la contratación, los préstamos y la aplicación de la ley. Garantizar la equidad en los algoritmos de IA es primordial, ya que los juicios injustos pueden surgir de sesgos cognitivos que a menudo no son reconocidos por sus creadores humanos. Abordar estos sesgos requiere una monitorización y validación continuas de los modelos de IA para mantener su confiabilidad."),
        ("h", "Privacidad"),
        ("p", "La dependencia de los sistemas de IA en grandes cantidades de datos personales plantea importantes preocupaciones sobre la privacidad. Proteger la información sensible del uso indebido y el acceso no autorizado es fundamental, lo que requiere estrategias robustas de protección de datos, como la anonimización, el cifrado y controles de acceso estrictos. Además, el cumplimiento de regulaciones como el Reglamento General de Protección de Datos (GDPR) y la Ley de Privacidad del Consumidor de California (CCPA) es esencial para la gobernanza ética de la IA, requiriendo auditorías regulares y avisos de privacidad claros para los usuarios."),
        ("h", "Responsabilidad"),
        ("p", "A medida que las tecnologías de IA evolucionan, la cuestión de la responsabilidad se vuelve cada vez más compleja. La opacidad de muchos modelos de IA complica los esfuerzos para garantizar la transparencia y la equidad en sus procesos de toma de decisiones. Esto plantea preocupaciones sobre quién es responsable de las acciones de los sistemas autónomos, particularmente en áreas de alto riesgo como la atención médica y los vehículos autónomos, donde la seguridad y la confiabilidad son primordiales. Los marcos éticos que definen la responsabilidad y la rendición de cuentas en la IA son necesarios para navegar estos desafíos."),
        ("h", "Transparencia"),
        ("p", "La transparencia en la IA implica hacer que los procesos de toma de decisiones de los sistemas de IA sean comprensibles para diversas partes interesadas. Desarrollar políticas accionables que promuevan la transparencia es crucial para fomentar la confianza y mitigar las preocupaciones éticas asociadas con el uso de la IA. Participar en investigaciones y consultas exhaustivas puede ayudar a las organizaciones a diseñar tecnologías de IA que respeten los valores humanos y promuevan estándares éticos."),
    ]),

    ("Gobernanza y regulación", [
        ("p", "La gobernanza y regulación de la inteligencia artificial (IA) son áreas de preocupación cada vez más reconocidas a medida que la tecnología continúa avanzando e integrándose en varios sectores. Los esfuerzos regulatorios se están implementando a nivel mundial, con iniciativas notables en regiones como la Unión Europea (UE), Brasil y Japón. Estos esfuerzos tienen como objetivo aclarar y unificar las diversas corrientes de gobernanza de la IA, aunque su efectividad depende en gran medida de los mecanismos prácticos de implementación y aplicación:"),
        ("h", "Desafíos en la Aplicación"),
        ("p", "Uno de los principales desafíos en la aplicación de la regulación de la IA radica en identificar las entidades legales responsables y probar las reclamaciones en su contra. Las víctimas de posibles violaciones deben navegar por sistemas legales complejos para establecer la responsabilidad, la intención y encontrar tribunales competentes para hacer cumplir las decisiones. En muchos casos, las protecciones legales bien establecidas, como los derechos del consumidor y los derechos de propiedad intelectual, se aplican de manera inadecuada en el ámbito digital, lo que lleva a una situación en la que las empresas tecnológicas pueden operar con una sensación de inmunidad mientras defienden robustamente su propiedad intelectual. Esto ha fomentado una cultura a menudo descrita como «Libertarismo de Internet», donde prevalece la creencia de que las soluciones tecnológicas pueden resolver de manera independiente los problemas sociales."),
        ("h", "Implementación de la Regulación"),
        ("p", "La implementación real de las regulaciones de la IA plantea dificultades adicionales, ya que puede desafiar los modelos de negocio y prácticas existentes. Existe una tendencia entre ciertas partes interesadas, como las empresas y las organizaciones militares, a participar en «lavado de ética», lo que les permite mantener una imagen pública favorable mientras continúan con prácticas potencialmente dañinas. En consecuencia, los desarrollos de políticas reales pueden enfrentar resistencia que prefieren el statu quo sobre las restricciones legalmente vinculantes. En la UE, por ejemplo, la propuesta de la Ley de IA de la UE ha provocado llamadas a refinamientos para asegurar su viabilidad y aplicabilidad. La ley está diseñada para establecer un marco legal que enfatice las consideraciones éticas en el despliegue de la IA, pero también subraya las complejidades involucradas en traducir teorías éticas en políticas accionables."),
        ("h", "Direcciones Futuras e Involucramiento de las Partes Interesadas"),
        ("p", "Existe un reconocimiento creciente de que la gobernanza efectiva requiere más que solo marcos legales; necesita un compromiso de todas las partes interesadas para priorizar las consideraciones éticas en el desarrollo y despliegue de la IA. La regulación gubernamental se ve como un factor clave para fomentar este compromiso, ya que puede incentivar a las empresas a priorizar los problemas éticos y apoyar a los profesionales de la ética de la IA en su trabajo. Además, los esfuerzos legislativos, como la Ley de Divulgación de Inteligencia Artificial Política (PAID) en los Estados Unidos, tienen como objetivo aumentar la transparencia sobre el uso de la IA en las comunicaciones políticas, destacando la necesidad de regulaciones específicas de dominio que aborden los desafíos únicos que plantean las tecnologías de IA. A medida que el panorama de la IA continúa evolucionando, la interacción entre la ética y la gobernanza seguirá siendo un área vital de enfoque. Será crucial para los reguladores no solo reaccionar a los desafíos emergentes, sino también establecer proactivamente marcos que fomenten la innovación responsable y mitiguen los posibles riesgos asociados con la IA."),
    ]),

    ("Casos de estudio", [
        ("p", "La exploración de consideraciones éticas en la inteligencia artificial se informa significativamente a través de estudios de caso del mundo real que ilustran las complejas interacciones entre la tecnología y los valores sociales. Los Diálogos de Princeton sobre IA y Ética han desarrollado una serie de estudios de caso ficticios diseñados para provocar reflexión y discusión sobre varios dilemas éticos que surgen de la integración de la IA en la sociedad. Estos estudios de caso fueron elaborados a través de una colaboración entre el Centro Universitario de Valores Humanos (UCHV) y el Centro de Política de Tecnología de la Información (CITP) en la Universidad de Princeton, comenzando en 2017-18."),
        ("h", "Visión General de los Estudios de Caso"),
        ("p", "Los estudios de caso publicados por los Diálogos de Princeton abarcan seis análisis exhaustivos que abordan cuestiones apremiantes en la intersección de la IA, la ética y la sociedad. Cada estudio aborda un conjunto distinto de desafíos éticos, promoviendo una comprensión de los compromisos morales y prácticos que son inherentes al despliegue de sistemas de IA."),
        ("h", "Resúmenes de los Estudios de Caso"),
        ("b", "Aplicación de Salud Automatizada: ", "este estudio de caso plantea preocupaciones sobre la legitimidad, el paternalismo, la transparencia, la censura y la desigualdad en el contexto de la tecnología de la salud."),
        ("b", "Identificación Dinámica de Sonidos: ", "centrado en cuestiones como los derechos, los daños representacionales, la neutralidad y la responsabilidad descendente, este estudio examina las implicaciones de las tecnologías de identificación de sonidos."),
        ("b", "Optimización de Escuelas: ", "abordando la privacidad, la autonomía, el consecuencialismo y la retórica, este caso profundiza en el uso de la IA en entornos educativos y su impacto en la dinámica entre estudiantes y profesores."),
        ("b", "Chatbots de Aplicación de la Ley: ", "este estudio discute las implicaciones éticas que rodean la automatización, la ética de la investigación y la soberanía en las aplicaciones de la ley."),
        ("b", "Contratación por Máquina: ", "destacando los desafíos del sesgo y la discriminación, este caso explora el impacto de la IA en los procesos de reclutamiento y las preocupaciones éticas asociadas."),
    ]),

    ("Conclusión", [
        ("p", "La ética en la inteligencia artificial no debe entenderse como un freno para la innovación, sino como un pilar fundamental e indispensable para guiar su desarrollo y despliegue de manera responsable. A lo largo del análisis sobre el impacto de los sistemas automatizados, queda patente que los desafíos relacionados con el sesgo, la privacidad, la transparencia y la rendición de cuentas no pueden resolverse mediante una actitud meramente reactiva o confiando exclusivamente en soluciones tecnológicas. Por el contrario, se requiere un compromiso activo y coordinado entre desarrolladores, reguladores, líderes industriales, académicos y la sociedad civil para integrar la ética desde la concepción misma de los algoritmos. En definitiva, el futuro de la inteligencia artificial dependerá de nuestra capacidad para subordinar el progreso técnico a los valores morales y los derechos humanos, asegurando así que la tecnología sirva como una herramienta de equidad, justicia y bienestar para toda la sociedad."),
    ]),

    ("Bibliografía", [
        ("ref", "García, L. P. (2025, enero 8). Interacción entre la ética y la Inteligencia Artificial. Labor Hospitalaria. https://www.laborhospitalaria.com/interaccion-entre-la-etica-y-la-inteligencia-artificial/"),
        ("ref", "IBM Responsible Technology Board, Clark, B., & Kosinski, M. (2021, septiembre 17). ¿Qué es la ética de la IA? Ibm.com. https://www.ibm.com/mx-es/think/topics/ai-ethics"),
        ("ref", "¿Qué es la ética de la inteligencia artificial? (s/f). Sap.com. Recuperado el 28 de septiembre de 2026, de https://www.sap.com/latinamerica/resources/what-is-ai-ethics"),
        ("ref", "Aggarwal, V. (2023, Octubre 12). Senate Leaders Propose New Bipartisan Framework for AI Regulation. https://jolt.law.harvard.edu/digest/senate-leaders-propose-new-bipartisan-framework-for-ai-regulation"),
        ("ref", "Ali, S.J., Christin, A., Smart, A., Katila, R. (2023, Diciembre 7). Policy Brief Walking the Walk of AI Ethics in Technology Companies. Stanford University Human-Centered Artificial Intelligence. https://hai.stanford.edu/policy-brief-walking-walk-ai-ethics-technology-companies"),
        ("ref", "Cave, B. US state-by-state AI legislation snapshot. BCLP. https://www.bclplaw.com/en-US/events-insights-news/us-state-by-state-artificial-intelligence-legislation-snapshot.html"),
    ]),
]

URL_LINEA_TIEMPO = "https://prezi.com/craft?load=7f12507e-0e83-4f6b-a7f2-bc19e4cb0cea&referral_token=df7VCIlnB3FN"

# ==========================================
# PALETA DE COLORES
# ==========================================
BG_MAIN = "#F1F5F9"
BG_SIDEBAR = "#0B192C"
BG_HEADER = "#08101E"
BG_CARD = "#FFFFFF"

COLOR_TEXT_WHITE = "#FFFFFF"
COLOR_TEXT_MUTED_SIDEBAR = "#94A3B8"
COLOR_TEXT_DARK = "#0F172A"
COLOR_TEXT_MUTED = "#64748B"
COLOR_BORDER = "#E2E8F0"

CARD_COLORS = [
    {"bg": "#EBF3FF", "btn": "#2563EB", "num": "1", "icon": "💡", "title": "¿Qué es la IA?", "desc": "Introducción a los conceptos fundamentales."},
    {"bg": "#E6F7F5", "btn": "#0D9488", "num": "2", "icon": "📅", "title": "Línea de Tiempo", "desc": "Recorrido web interactivo por la historia de la IA."},
    {"bg": "#FFF7ED", "btn": "#EA580C", "num": "3", "icon": "🧠", "title": "Áreas de Conocimiento", "desc": "Disciplinas principales que integran la IA."},
    {"bg": "#F3E8FF", "btn": "#7C3AED", "num": "4", "icon": "📊", "title": "Clasificación de la IA", "desc": "Infografías explicativas de IA Débil, Fuerte y Superinteligente."},
    {"bg": "#E0F2FE", "btn": "#0284C7", "num": "5", "icon": "📖", "title": "Glosario", "desc": "Buscador interactivo de conceptos sobre IA Generativa."},
    {"bg": "#FCE7F3", "btn": "#DB2777", "num": "6", "icon": "⚖️", "title": "Ética de la IA", "desc": "Ensayo sobre ética y aspectos sociales de la IA."}
]

# ==========================================
# FUNCIONES PARA DISEÑO REDONDEADO (CANVAS)
# ==========================================
def crear_rectangulo_redondeado(canvas, x1, y1, x2, y2, radius=20, **kwargs):
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)

# ==========================================
# CLASE PRINCIPAL
# ==========================================
class AplicacionIA:
    def __init__(self, root):
        self.root = root
        self.root.title("Portal Educativo de Inteligencia Artificial")
        self.root.geometry("1200x720")
        self.root.configure(bg=BG_MAIN)
        self.root.minsize(1000, 650)

        self.imagenes_cache = []
        self.botones_nav = []

        self.crear_layout_base()
        self.vista_bienvenida()

    def crear_layout_base(self):
        # Header Superior
        self.header_frame = tk.Frame(self.root, bg=BG_HEADER, height=55)
        self.header_frame.pack(side=tk.TOP, fill=tk.X)
        self.header_frame.pack_propagate(False)

        logo_frame = tk.Frame(self.header_frame, bg=BG_HEADER)
        logo_frame.pack(side=tk.LEFT, padx=20)

        logo_canvas = tk.Canvas(logo_frame, width=34, height=34, bg=BG_HEADER, highlightthickness=0)
        logo_canvas.pack(side=tk.LEFT, padx=(0, 10))
        logo_canvas.create_oval(1, 1, 33, 33, fill="#2563EB", outline="")
        logo_canvas.create_text(17, 17, text="🤖", font=("Segoe UI", 14))

        lbl_logo = tk.Label(logo_frame, text="Hub IA", font=("Segoe UI", 15, "bold"), fg=COLOR_TEXT_WHITE, bg=BG_HEADER)
        lbl_logo.pack(side=tk.LEFT)

        user_frame = tk.Frame(self.header_frame, bg=BG_HEADER)
        user_frame.pack(side=tk.RIGHT, padx=20)

        lbl_user = tk.Label(user_frame, text="Portal Educativo de Inteligencia Artificial", font=("Segoe UI", 10), fg=COLOR_TEXT_MUTED_SIDEBAR, bg=BG_HEADER)
        lbl_user.pack(side=tk.RIGHT, padx=(10, 0))

        avatar_canvas = tk.Canvas(user_frame, width=30, height=30, bg=BG_HEADER, highlightthickness=0)
        avatar_canvas.pack(side=tk.RIGHT)
        avatar_canvas.create_oval(1, 1, 29, 29, fill="#334155", outline="")
        avatar_canvas.create_text(15, 15, text="👤", font=("Segoe UI", 12))

        # Contenedor Cuerpo
        self.body_frame = tk.Frame(self.root, bg=BG_MAIN)
        self.body_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Sidebar Izquierda
        self.sidebar_frame = tk.Frame(self.body_frame, bg=BG_SIDEBAR, width=220)
        self.sidebar_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar_frame.pack_propagate(False)

        # Área Principal
        self.main_container = tk.Frame(self.body_frame, bg=BG_MAIN, padx=25, pady=20)
        self.main_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.crear_menu_sidebar()

    def crear_menu_sidebar(self):
        opciones = [
            ("Inicio", self.vista_bienvenida, "🏠"),
            ("¿Qué es la IA?", self.vista_que_es_ia, "1"),
            ("Línea de Tiempo", self.vista_linea_tiempo, "2"),
            ("Áreas de Conocimiento", self.vista_areas_conocimiento, "3"),
            ("Clasificación de la IA", self.vista_clasificacion_ia, "4"),
            ("Glosario", self.vista_glosario, "5"),
            ("Ética de la IA", self.vista_etica_ia, "6")
        ]

        nav_top = tk.Frame(self.sidebar_frame, bg=BG_SIDEBAR)
        nav_top.pack(side=tk.TOP, fill=tk.X, pady=(15, 0))

        for idx, (texto, comando, num) in enumerate(opciones):
            self.crear_item_sidebar(nav_top, idx, texto, comando, num)

        # Pie con ilustración
        s_footer = tk.Frame(self.sidebar_frame, bg=BG_SIDEBAR, pady=20, padx=15)
        s_footer.pack(side=tk.BOTTOM, fill=tk.X)

        lbl_brain = tk.Label(s_footer, text="🧠", font=("Segoe UI", 42), bg=BG_SIDEBAR)
        lbl_brain.pack()

        lbl_slogan = tk.Label(
            s_footer,
            text="Aprende • Explora • Construye\nel futuro con IA",
            font=("Segoe UI", 8),
            fg=COLOR_TEXT_MUTED_SIDEBAR,
            bg=BG_SIDEBAR,
            justify="center"
        )
        lbl_slogan.pack(pady=(5, 0))

    def crear_item_sidebar(self, parent, idx, texto, comando, icono_num):
        es_inicio = (idx == 0)

        fila = tk.Frame(parent, bg=BG_SIDEBAR, cursor="hand2")
        fila.pack(fill=tk.X, padx=12, pady=3)

        badge = tk.Canvas(fila, width=30, height=30, bg=BG_SIDEBAR, highlightthickness=0)
        badge.pack(side=tk.LEFT, padx=(6, 10), pady=6)

        etiqueta = tk.Label(
            fila, text=texto, font=("Segoe UI", 10, "bold"),
            fg=COLOR_TEXT_WHITE, bg=BG_SIDEBAR, anchor="w", cursor="hand2"
        )
        etiqueta.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=6)

        registro = {
            "frame": fila, "badge": badge, "label": etiqueta,
            "es_inicio": es_inicio, "icono_num": icono_num
        }
        self.botones_nav.append(registro)

        widgets_clic = [fila, badge, etiqueta]
        for w in widgets_clic:
            w.bind("<Button-1>", lambda e, b_idx=idx, cmd=comando: self.seleccionar_item_sidebar(b_idx, cmd))

        self.pintar_item_sidebar(registro, activo=es_inicio)

    def pintar_item_sidebar(self, registro, activo):
        badge = registro["badge"]
        badge.delete("all")

        if registro["es_inicio"]:
            fondo_fila = "#2563EB" if activo else BG_SIDEBAR
            color_texto = COLOR_TEXT_WHITE if activo else COLOR_TEXT_MUTED_SIDEBAR
            badge.configure(bg=fondo_fila)
            badge.create_text(15, 15, text="🏠", font=("Segoe UI", 12))
        else:
            fondo_fila = "#152238" if activo else BG_SIDEBAR
            color_circulo = "#2563EB" if activo else "#1E293B"
            color_texto = COLOR_TEXT_WHITE if activo else COLOR_TEXT_MUTED_SIDEBAR
            badge.configure(bg=fondo_fila)
            badge.create_oval(1, 1, 29, 29, fill=color_circulo, outline="")
            badge.create_text(15, 15, text=registro["icono_num"], font=("Segoe UI", 10, "bold"), fill="#FFFFFF")

        registro["frame"].config(bg=fondo_fila)
        registro["label"].config(bg=fondo_fila, fg=color_texto)

    def seleccionar_item_sidebar(self, idx_activo, comando):
        for i, registro in enumerate(self.botones_nav):
            self.pintar_item_sidebar(registro, activo=(i == idx_activo))
        comando()

    def limpiar_contenedor(self):
        self.imagenes_cache.clear()
        for widget in self.main_container.winfo_children():
            widget.destroy()

    # --- PANTALLA DE BIENVENIDA ---
    def vista_bienvenida(self):
        self.limpiar_contenedor()

        # ---------- Banner redondeado ----------
        banner_canvas = tk.Canvas(self.main_container, bg=BG_MAIN, height=150, highlightthickness=0)
        banner_canvas.pack(fill=tk.X, pady=(0, 20))
        banner_canvas.pack_propagate(False)

        def _dibujar_banner(event=None):
            banner_canvas.delete("all")
            w = banner_canvas.winfo_width()
            h = banner_canvas.winfo_height()
            if w < 2 or h < 2:
                return
            crear_rectangulo_redondeado(banner_canvas, 1, 1, w - 1, h - 1, radius=25, fill="#DCEBFF", outline="")

            # Línea de acento
            banner_canvas.create_rectangle(35, 38, 75, 42, fill="#2563EB", outline="")

            # Textos
            banner_canvas.create_text(35, 65, text="Bienvenido al Portal de IA", font=("Segoe UI", 22, "bold"), fill=COLOR_TEXT_DARK, anchor="w")
            banner_canvas.create_text(35, 98, text="Explora los módulos navegando desde la barra superior.", font=("Segoe UI", 11), fill=COLOR_TEXT_MUTED, anchor="w")

            # Ilustración robot/cerebro a la derecha
            banner_canvas.create_text(w - 60, h / 2, text="🧠", font=("Segoe UI", 46), anchor="e")
            banner_canvas.create_text(w - 150, h / 2, text="🤖", font=("Segoe UI", 46), anchor="e")

        banner_canvas.bind("<Configure>", _dibujar_banner)

        # ---------- Tarjetas de módulos ----------
        cards_container = tk.Frame(self.main_container, bg=BG_MAIN)
        cards_container.pack(fill=tk.BOTH, expand=True)

        for i in range(len(CARD_COLORS)):
            cards_container.columnconfigure(i, weight=1, uniform="cards")
        cards_container.rowconfigure(0, weight=1)

        comandos_vistas = [
            self.vista_que_es_ia,
            self.vista_linea_tiempo,
            self.vista_areas_conocimiento,
            self.vista_clasificacion_ia,
            self.vista_glosario,
            self.vista_etica_ia
        ]

        for i, config in enumerate(CARD_COLORS):
            self.crear_tarjeta_modulo(cards_container, i, config, comandos_vistas[i])

    def crear_tarjeta_modulo(self, parent, i, config, comando_vista):
        card_frame = tk.Frame(parent, bg=BG_MAIN)
        card_frame.grid(row=0, column=i, padx=4, pady=5, sticky="nsew")

        c_canvas = tk.Canvas(card_frame, bg=BG_MAIN, highlightthickness=0)
        c_canvas.pack(fill=tk.BOTH, expand=True)

        fondo_id = {"rect": None}

        def _dibujar_fondo(event=None):
            w = c_canvas.winfo_width()
            h = c_canvas.winfo_height()
            if w < 2 or h < 2:
                return
            if fondo_id["rect"] is not None:
                c_canvas.delete(fondo_id["rect"])
            fondo_id["rect"] = crear_rectangulo_redondeado(
                c_canvas, 1, 1, w - 1, h - 1, radius=18, fill=config["bg"], outline=COLOR_BORDER
            )
            c_canvas.tag_lower(fondo_id["rect"])

        c_canvas.bind("<Configure>", _dibujar_fondo)

        # Contenido (se coloca encima del canvas, ocupando todo el espacio)
        inner = tk.Frame(c_canvas, bg=config["bg"])

        def _ajustar_inner(event=None):
            w = c_canvas.winfo_width()
            h = c_canvas.winfo_height()
            if w < 2 or h < 2:
                return
            c_canvas.delete("ventana_inner")
            c_canvas.create_window(
                w / 2, h / 2, window=inner, width=w - 24, height=h - 24,
                anchor="center", tags="ventana_inner"
            )
            ancho_texto = max(80, w - 44)
            lbl_c_title.config(wraplength=ancho_texto)
            lbl_c_desc.config(wraplength=ancho_texto)

        c_canvas.bind("<Configure>", lambda e: (_dibujar_fondo(e), _ajustar_inner(e)))

        # Círculo con el número del módulo
        badge_canvas = tk.Canvas(inner, width=28, height=28, bg=config["bg"], highlightthickness=0)
        badge_canvas.pack(anchor="w", pady=(6, 8))
        badge_canvas.create_oval(1, 1, 27, 27, fill=config["btn"], outline="")
        badge_canvas.create_text(14, 14, text=config["num"], font=("Segoe UI", 10, "bold"), fill="#FFFFFF")

        # Círculo grande con el ícono
        icono_canvas = tk.Canvas(inner, width=70, height=70, bg=config["bg"], highlightthickness=0)
        icono_canvas.pack(pady=(0, 12))
        icono_canvas.create_oval(2, 2, 68, 68, fill=config["btn"], outline="")
        icono_canvas.create_text(35, 35, text=config["icon"], font=("Segoe UI", 24), fill="#FFFFFF")

        lbl_c_title = tk.Label(
            inner, text=config["title"], font=("Segoe UI", 10, "bold"),
            fg=COLOR_TEXT_DARK, bg=config["bg"], wraplength=110, justify="center"
        )
        lbl_c_title.pack(pady=(0, 6))

        lbl_c_desc = tk.Label(
            inner, text=config["desc"], font=("Segoe UI", 8), fg=COLOR_TEXT_MUTED,
            bg=config["bg"], wraplength=110, justify="center"
        )
        lbl_c_desc.pack(fill=tk.X, expand=True, pady=(0, 10))

        btn_ver = tk.Button(
            inner,
            text="Ver módulo  →",
            font=("Segoe UI", 9, "bold"),
            fg="#FFFFFF",
            bg=config["btn"],
            activebackground=config["btn"],
            activeforeground="#FFFFFF",
            bd=0,
            cursor="hand2",
            pady=8,
            command=lambda idx=i + 1, cmd=comando_vista: self.seleccionar_item_sidebar(idx, cmd)
        )
        btn_ver.pack(fill=tk.X, side=tk.BOTTOM, pady=(0, 4))

    # --- VISTA 1: ¿Qué es la IA? ---
    def vista_que_es_ia(self):
        self.limpiar_contenedor()
        card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=35, pady=35)
        card.pack(fill=tk.BOTH, expand=True)

        lbl_title = tk.Label(card, text="¿Qué es la Inteligencia Artificial?", font=("Segoe UI", 18, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD)
        lbl_title.pack(anchor=tk.W, pady=(0, 15))

        texto = (
            "La Inteligencia Artificial (IA) es un campo de la informática que se enfoca en "
            "crear sistemas capaces de realizar tareas que normalmente requerirían inteligencia humana. "
            "Estas tareas incluyen el aprendizaje, el razonamiento, la resolución de problemas, la percepción "
            "y la comprensión del lenguaje natural.\n\n"
            "Con la llegada de la IA Generativa, los sistemas no solo procesan o clasifican información, "
            "sino que también son capaces de crear contenido original como texto, imágenes, audio y código a "
            "partir de patrones aprendidos de grandes conjuntos de datos."
        )

        txt_info = tk.Text(card, font=("Segoe UI", 11), fg=COLOR_TEXT_DARK, bg=BG_CARD, bd=0, wrap=tk.WORD, spacing2=6)
        txt_info.insert(tk.END, texto)
        txt_info.config(state=tk.DISABLED)
        txt_info.pack(fill=tk.BOTH, expand=True)

    # --- VISTA 2: Línea de Tiempo ---
    def vista_linea_tiempo(self):
        self.limpiar_contenedor()
        card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=35, pady=35)
        card.pack(fill=tk.BOTH, expand=True)

        lbl_title = tk.Label(card, text="Línea de Tiempo Interactiva", font=("Segoe UI", 18, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD)
        lbl_title.pack(anchor=tk.W, pady=(0, 10))

        lbl_info = tk.Label(
            card, 
            text="Haz clic en el siguiente botón para abrir la línea de tiempo completa en tu navegador web:",
            font=("Segoe UI", 11), fg=COLOR_TEXT_MUTED, bg=BG_CARD, justify="left"
        )
        lbl_info.pack(anchor=tk.W, pady=(0, 20))

        btn_abrir = tk.Button(
            card,
            text="🌐 Abrir Línea de Tiempo en el Navegador",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg="#0D9488",
            activebackground="#0F766E",
            activeforeground="#FFFFFF",
            bd=0,
            padx=20,
            pady=12,
            cursor="hand2",
            command=lambda: webbrowser.open(URL_LINEA_TIEMPO)
        )
        btn_abrir.pack(anchor=tk.W)

    # --- VISTA 3: Áreas de Conocimiento ---
    def vista_areas_conocimiento(self):
        self.limpiar_contenedor()
        card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=35, pady=35)
        card.pack(fill=tk.BOTH, expand=True)

        lbl_title = tk.Label(card, text="Áreas de Conocimiento", font=("Segoe UI", 18, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD)
        lbl_title.pack(anchor=tk.W, pady=(0, 15))

        txt_areas = tk.Text(card, font=("Segoe UI", 11), bg=BG_CARD, bd=0, wrap=tk.WORD, spacing1=6, spacing3=6)
        for area, desc in AREAS_CONOCIMIENTO.items():
            txt_areas.insert(tk.END, f"📌 {area}\n", "area_tag")
            txt_areas.insert(tk.END, f"   {desc}\n\n")

        txt_areas.tag_config("area_tag", font=("Segoe UI", 11, "bold"), foreground=COLOR_TEXT_DARK)
        txt_areas.config(state=tk.DISABLED)
        txt_areas.pack(fill=tk.BOTH, expand=True)

    # --- VISTA 6: Ética y Aspectos Sociales de la IA ---
    def vista_etica_ia(self):
        self.limpiar_contenedor()
        color_modulo = CARD_COLORS[5]["btn"]
        color_suave = CARD_COLORS[5]["bg"]

        card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=25, pady=20)
        card.pack(fill=tk.BOTH, expand=True)

        tk.Label(card, text="Ética y Aspectos Sociales de la IA", font=("Segoe UI", 18, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD).pack(anchor=tk.W)
        tk.Label(card, text=ETICA_AUTOR, font=("Segoe UI", 9), fg=COLOR_TEXT_MUTED, bg=BG_CARD).pack(anchor=tk.W, pady=(2, 12))

        cuerpo = tk.Frame(card, bg=BG_CARD)
        cuerpo.pack(fill=tk.BOTH, expand=True)

        # ---------- Índice de secciones (izquierda) ----------
        nav = tk.Frame(cuerpo, bg=BG_CARD, width=200)
        nav.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        nav.pack_propagate(False)

        # ---------- Lector (derecha) ----------
        lector = tk.Frame(cuerpo, bg=BG_CARD)
        lector.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scroll = ttk.Scrollbar(lector, orient=tk.VERTICAL)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

        txt = tk.Text(
            lector, wrap=tk.WORD, bd=0, bg=BG_CARD, fg=COLOR_TEXT_DARK,
            font=("Segoe UI", 11), padx=12, pady=6, spacing1=2, spacing3=8,
            cursor="arrow", yscrollcommand=scroll.set
        )
        txt.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.config(command=txt.yview)

        txt.tag_config("titulo", font=("Segoe UI", 16, "bold"), foreground=color_modulo, spacing3=10)
        txt.tag_config("sub", font=("Segoe UI", 12, "bold"), foreground=COLOR_TEXT_DARK, spacing1=8, spacing3=4)
        txt.tag_config("negrita", font=("Segoe UI", 11, "bold"))
        txt.tag_config("termino", font=("Segoe UI", 11, "bold"), foreground=color_modulo)
        txt.tag_config("viñeta", lmargin1=16, lmargin2=34)
        txt.tag_config("subviñeta", lmargin1=44, lmargin2=62)
        txt.tag_config("ref", lmargin1=0, lmargin2=24, spacing3=10)

        botones = []
        enlaces = []  # etiquetas de hipervínculos de la sección actual

        def _mostrar_seccion(idx):
            titulo, bloques = ETICA_IA[idx]

            for t in enlaces:
                txt.tag_delete(t)
            enlaces.clear()

            txt.config(state=tk.NORMAL)
            txt.delete("1.0", tk.END)
            txt.insert(tk.END, titulo + "\n", "titulo")

            for bloque in bloques:
                tipo = bloque[0]
                if tipo == "p":
                    txt.insert(tk.END, bloque[1] + "\n")
                elif tipo == "h":
                    txt.insert(tk.END, bloque[1] + "\n", "sub")
                elif tipo in ("b", "sub"):
                    marca = "viñeta" if tipo == "b" else "subviñeta"
                    simbolo = "•  " if tipo == "b" else "–  "
                    txt.insert(tk.END, simbolo, marca)
                    txt.insert(tk.END, bloque[1], ("negrita", marca))
                    txt.insert(tk.END, bloque[2] + "\n", marca)
                elif tipo == "def":
                    txt.insert(tk.END, bloque[1], "termino")
                    txt.insert(tk.END, ": " + bloque[2] + "\n")
                elif tipo == "ref":
                    for parte in re.split(r"(https?://\S+)", bloque[1]):
                        if parte.startswith("http"):
                            nombre = f"enlace_{len(enlaces)}"
                            enlaces.append(nombre)
                            txt.insert(tk.END, parte, ("ref", nombre))
                            txt.tag_config(nombre, foreground="#2563EB", underline=True)
                            txt.tag_bind(nombre, "<Button-1>", lambda e, u=parte: webbrowser.open(u))
                            txt.tag_bind(nombre, "<Enter>", lambda e: txt.config(cursor="hand2"))
                            txt.tag_bind(nombre, "<Leave>", lambda e: txt.config(cursor="arrow"))
                        elif parte:
                            txt.insert(tk.END, parte, "ref")
                    txt.insert(tk.END, "\n", "ref")

            txt.config(state=tk.DISABLED)
            txt.yview_moveto(0)

            for i, b in enumerate(botones):
                activo = (i == idx)
                b.config(
                    bg=color_modulo if activo else BG_CARD,
                    fg="#FFFFFF" if activo else COLOR_TEXT_DARK
                )

        for i, (titulo, _) in enumerate(ETICA_IA):
            b = tk.Button(
                nav, text=titulo, font=("Segoe UI", 10, "bold"), anchor="w",
                bd=0, relief=tk.FLAT, cursor="hand2", padx=12, pady=7,
                bg=BG_CARD, fg=COLOR_TEXT_DARK,
                activebackground=color_suave, activeforeground=COLOR_TEXT_DARK,
                command=lambda idx=i: _mostrar_seccion(idx)
            )
            b.pack(fill=tk.X, pady=2)
            botones.append(b)

        _mostrar_seccion(0)

    # --- VISTA 4: Clasificación de la IA ---
    def vista_clasificacion_ia(self):
        self.limpiar_contenedor()
        card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=20, pady=20)
        card.pack(fill=tk.BOTH, expand=True)

        header_clasif = tk.Frame(card, bg=BG_CARD)
        header_clasif.pack(fill=tk.X, pady=(0, 10))

        lbl_title = tk.Label(header_clasif, text="Clasificación de la Inteligencia Artificial", font=("Segoe UI", 18, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD)
        lbl_title.pack(side=tk.LEFT)

        lbl_sub = tk.Label(header_clasif, text="🔍 (Haz clic en cualquier infografía para ampliar)", font=("Segoe UI", 9, "italic"), fg=COLOR_TEXT_MUTED, bg=BG_CARD)
        lbl_sub.pack(side=tk.LEFT, padx=(15, 0), pady=(5, 0))

        canvas = tk.Canvas(card, bg=BG_CARD, highlightthickness=0)
        scrollbar_v = ttk.Scrollbar(card, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=BG_CARD)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        win_id = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar_v.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_v.pack(side=tk.RIGHT, fill=tk.Y)

        images_container = tk.Frame(scrollable_frame, bg=BG_CARD)
        images_container.pack(fill=tk.BOTH, expand=True)

        for idx in range(3):
            images_container.columnconfigure(idx, weight=1)

        for col_idx, (titulo, ruta_img) in enumerate(IMAGENES_CLASIFICACION):
            col_frame = tk.Frame(images_container, bg=BG_CARD, padx=10, pady=5)
            col_frame.grid(row=0, column=col_idx, sticky="nsew")

            lbl_sub = tk.Label(col_frame, text=titulo, font=("Segoe UI", 10, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD)
            lbl_sub.pack(pady=(0, 8))

            if os.path.exists(ruta_img):
                try:
                    img_original = Image.open(ruta_img)
                    ancho_deseado = 260
                    proporcion = ancho_deseado / float(img_original.size[0])
                    alto_deseado = int((float(img_original.size[1]) * float(proporcion)))
                    
                    img_resized = img_original.resize((ancho_deseado, alto_deseado), Image.Resampling.LANCZOS)
                    tk_img = ImageTk.PhotoImage(img_resized)
                    
                    self.imagenes_cache.append(tk_img)

                    lbl_img = tk.Label(col_frame, image=tk_img, bg=BG_CARD, cursor="hand2")
                    lbl_img.pack(fill=tk.BOTH, expand=True)

                    lbl_img.bind("<Button-1>", lambda e, r=ruta_img, t=titulo: self.abrir_zoom_imagen(r, t))
                except Exception as e:
                    lbl_err = tk.Label(col_frame, text=f"Error al abrir la imagen:\n{e}", font=("Segoe UI", 8), fg="#EF4444", bg=BG_CARD)
                    lbl_err.pack(pady=20)
            else:
                lbl_err = tk.Label(
                    col_frame, 
                    text=f"⚠️ Archivo no encontrado:\n{os.path.basename(ruta_img)}", 
                    font=("Segoe UI", 8), 
                    fg="#EF4444", 
                    bg=BG_CARD,
                    justify="center"
                )
                lbl_err.pack(pady=20)

    # --- VENTANA EMERGENTE DE ZOOM ---
    def abrir_zoom_imagen(self, ruta_img, titulo):
        ventana_zoom = tk.Toplevel(self.root)
        ventana_zoom.title(f"Vista Detallada: {titulo}")
        ventana_zoom.geometry("850x850")
        ventana_zoom.configure(bg=BG_SIDEBAR)

        frame_top = tk.Frame(ventana_zoom, bg=BG_SIDEBAR, pady=10)
        frame_top.pack(fill=tk.X)

        lbl_info = tk.Label(frame_top, text=f"🔎 {titulo}", font=("Segoe UI", 11, "bold"), fg="#FFFFFF", bg=BG_SIDEBAR)
        lbl_info.pack()

        frame_canvas = tk.Frame(ventana_zoom, bg=BG_CARD)
        frame_canvas.pack(fill=tk.BOTH, expand=True)

        scroll_y = ttk.Scrollbar(frame_canvas, orient=tk.VERTICAL)
        scroll_x = ttk.Scrollbar(frame_canvas, orient=tk.HORIZONTAL)

        canvas_zoom = tk.Canvas(frame_canvas, bg="#0F172A", xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set, highlightthickness=0)
        scroll_y.config(command=canvas_zoom.yview)
        scroll_x.config(command=canvas_zoom.xview)

        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        canvas_zoom.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        img_orig = Image.open(ruta_img)
        ancho_hd = 800
        prop = ancho_hd / float(img_orig.size[0])
        alto_hd = int((float(img_orig.size[1]) * float(prop)))

        img_hd = img_orig.resize((ancho_hd, alto_hd), Image.Resampling.LANCZOS)
        tk_img_hd = ImageTk.PhotoImage(img_hd)

        ventana_zoom.image_ref = tk_img_hd
        canvas_zoom.create_image(0, 0, image=tk_img_hd, anchor="nw")
        canvas_zoom.config(scrollregion=(0, 0, ancho_hd, alto_hd))

    # --- VISTA 5: Glosario de Términos (RESTABLECIDO) ---
    def vista_glosario(self):
        self.limpiar_contenedor()

        left_card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, bd=0)
        left_card.pack(side=tk.LEFT, fill=tk.Y, expand=False, padx=(0, 10))
        left_card.config(width=340)
        left_card.pack_propagate(False)

        left_inner = tk.Frame(left_card, bg=BG_CARD, padx=15, pady=15)
        left_inner.pack(fill=tk.BOTH, expand=True)

        lbl_search = tk.Label(left_inner, text="BUSCAR TÉRMINO", font=("Segoe UI", 9, "bold"), fg=COLOR_TEXT_MUTED, bg=BG_CARD)
        lbl_search.pack(anchor=tk.W, pady=(0, 5))

        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", self.filtrar_terminos)
        search_entry = tk.Entry(left_inner, textvariable=self.search_var, font=("Segoe UI", 10), bg="#F8FAFC", fg=COLOR_TEXT_DARK, bd=1, relief=tk.SOLID)
        search_entry.pack(fill=tk.X, ipady=5, pady=(0, 12))

        list_container = tk.Frame(left_inner, bg=BG_CARD)
        list_container.pack(fill=tk.BOTH, expand=True)

        scrollbar_v = ttk.Scrollbar(list_container, orient=tk.VERTICAL)
        self.listbox = tk.Listbox(
            list_container, selectmode=tk.SINGLE,
            yscrollcommand=scrollbar_v.set,
            font=("Segoe UI", 9), bg=BG_CARD, fg=COLOR_TEXT_DARK,
            selectbackground="#2563EB", selectforeground="#FFFFFF",
            bd=0, highlightthickness=0, activestyle="none"
        )
        scrollbar_v.config(command=self.listbox.yview)
        scrollbar_v.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.mostrar_definicion)

        right_card = tk.Frame(self.main_container, bg=BG_CARD, highlightbackground=COLOR_BORDER, highlightthickness=1, bd=0)
        right_card.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        right_inner = tk.Frame(right_card, bg=BG_CARD, padx=25, pady=25)
        right_inner.pack(fill=tk.BOTH, expand=True)

        self.lbl_concepto = tk.Label(right_inner, text="Selecciona un término de la lista", font=("Segoe UI", 13, "bold"), fg=COLOR_TEXT_DARK, bg=BG_CARD, anchor="w", wraplength=450, justify="left")
        self.lbl_concepto.pack(fill=tk.X, pady=(0, 10))

        divider = tk.Frame(right_inner, bg=COLOR_BORDER, height=1)
        divider.pack(fill=tk.X, pady=(0, 15))

        self.txt_descripcion = tk.Text(right_inner, wrap=tk.WORD, font=("Segoe UI", 11), fg=COLOR_TEXT_DARK, bg=BG_CARD, bd=0)
        self.txt_descripcion.pack(fill=tk.BOTH, expand=True)

        self.cargar_terminos(list(GLOSARIO.keys()))

    def cargar_terminos(self, terminos):
        self.listbox.delete(0, tk.END)
        for term in terminos:
            self.listbox.insert(tk.END, f" {term}")

    def filtrar_terminos(self, *args):
        busqueda = self.search_var.get().lower().strip()
        coincidencias = [term for term in GLOSARIO.keys() if busqueda in term.lower()]
        self.cargar_terminos(coincidencias)

    def mostrar_definicion(self, event):
        seleccion = self.listbox.curselection()
        if seleccion:
            termino = self.listbox.get(seleccion[0]).strip()
            definicion = GLOSARIO.get(termino, "Definición no encontrada.")

            self.lbl_concepto.config(text=termino, fg="#2563EB")
            self.txt_descripcion.config(state=tk.NORMAL)
            self.txt_descripcion.delete("1.0", tk.END)
            self.txt_descripcion.insert(tk.END, definicion)

            rutas_img = GLOSARIO_IMAGENES.get(termino)
            if rutas_img:
                if isinstance(rutas_img, str):
                    rutas_img = [rutas_img]

                for ruta_img in rutas_img:
                    if os.path.exists(ruta_img):
                        try:
                            img_original = Image.open(ruta_img)
                            ancho_deseado = 420
                            proporcion = ancho_deseado / float(img_original.size[0])
                            alto_deseado = int(float(img_original.size[1]) * proporcion)
                            img_resized = img_original.resize((ancho_deseado, alto_deseado), Image.Resampling.LANCZOS)
                            tk_img = ImageTk.PhotoImage(img_resized)
                            self.imagenes_cache.append(tk_img)

                            self.txt_descripcion.insert(tk.END, "\n\n")

                            lbl_img = tk.Label(self.txt_descripcion, image=tk_img, bg=BG_CARD, cursor="hand2")
                            lbl_img.bind("<Button-1>", lambda e, r=ruta_img, t=termino: self.abrir_zoom_imagen(r, t))
                            self.txt_descripcion.window_create(tk.END, window=lbl_img)

                            self.txt_descripcion.insert(tk.END, "\n")
                            self.txt_descripcion.insert(tk.END, "🔍 Haz clic en la imagen para ampliar\n", "pie_imagen")
                            self.txt_descripcion.tag_config(
                                "pie_imagen", font=("Segoe UI", 8, "italic"), foreground=COLOR_TEXT_MUTED
                            )
                        except Exception as e:
                            self.txt_descripcion.insert(tk.END, f"\n\n⚠️ Error al abrir la imagen:\n{e}")
                    else:
                        self.txt_descripcion.insert(
                            tk.END, f"\n\n⚠️ Imagen no encontrada: {os.path.basename(ruta_img)}"
                        )

            self.txt_descripcion.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionIA(root)
    root.mainloop()