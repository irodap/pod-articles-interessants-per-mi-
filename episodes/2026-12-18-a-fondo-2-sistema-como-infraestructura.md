---
title: "A fondo · El sistema de diseño como infraestructura"
date: 2026-12-18
order: 2
summary: "Análisis del artículo de Mariusz Cieśla sobre qué le pasa a un sistema de diseño cuando su lector principal es un agente: qué plantea, seis preguntas y cómo aplicarlo en un equipo pequeño que trabaja con proveedores."
sources:
  - title: "Design systems as infrastructure"
    url: "https://writing.mariusz.cc/design-systems-as-infrastructure/"
    author: "Mariusz Cieśla"
    via: "UX Collective"
---
A fondo. Hoy, qué significa decir que un sistema de diseño es infraestructura, y si eso cambia algo para un equipo pequeño.

Este episodio no es una lectura del artículo. Es un análisis propio a partir de él. Primero te cuento en pocas frases qué defiende el autor, y después me hago las preguntas que creo que hay que hacerle. El original es corto, se lee en tres minutos, y está enlazado en las notas.

Quién escribe y qué defiende.

Mariusz Cieśla es diseñador de producto y vive en Berlín. Escribe en su blog personal, y el artículo lo recogió UX Collective en su selección semanal.

Su tesis es que, cuando el código de las interfaces lo producen agentes de inteligencia artificial a gran velocidad, el sistema de diseño cambia de naturaleza. Deja de ser sobre todo una referencia compartida entre personas y pasa a ser infraestructura: la pieza que determina la calidad de lo que se genera y el tiempo que se tarda en sacarlo.

El argumento central es que un equipo humano absorbía las reglas no escritas en conversaciones, críticas y revisiones de código. Un agente no absorbe nada. Lee lo que hay y, donde falta, elige lo más probable con total seguridad. A la acumulación de esas pequeñas desviaciones la llama deriva de la experiencia.

De ahí saca dos consecuencias. El trabajo del diseñador de sistemas se desplaza hacia probar lo que generan los agentes y ajustar el sistema según los fallos. Y el sistema tiene que poder ser leído por máquinas, con datos en lugar de prosa y con comprobaciones automáticas antes de que una persona revise.

Hasta aquí, el autor. Ahora mis preguntas.

Primera pregunta. ¿Es una idea nueva, o es la de la semana pasada con otro nombre?

Se parece mucho. La semana pasada analizamos el artículo de TJ Pitre en el blog de Figma sobre la deriva en los sistemas de diseño. El diagnóstico es casi idéntico: los agentes no rellenan huecos con sentido común.

La diferencia está en el marco, y creo que el marco importa. Pitre hablaba de prevenir un problema. Cieśla propone cambiar de categoría. Una referencia se consulta. Una infraestructura se mantiene, se vigila y falla con consecuencias. Si aceptas la palabra, aceptas también que alguien responde de ella, que tiene presupuesto y que se mide. Mi lectura es que el artículo vale más por esa palabra que por sus recomendaciones concretas.

Que dos autores sin relación lleguen a lo mismo en dos semanas seguidas es, además, una señal. O es una moda del gremio, o es un problema real que mucha gente se está encontrando a la vez. Me inclino por lo segundo, pero conviene recordar que los dos viven de los sistemas de diseño.

Segunda pregunta. ¿Cuál es exactamente el mecanismo?

Hay una frase del argumento que me parece la más fina. El autor dice que la madurez de un sistema se nota en que ciertas decisiones se toman una sola vez. El espaciado, la jerarquía, qué componente va en qué caso. Quien no tiene eso resuelto vuelve a decidirlo en cada pantalla, y cada vez un poco distinto.

Con personas, ese coste era lento y visible. Alguien preguntaba en el chat. Con agentes, la pregunta no se hace. El agente decide solo, deprisa y muchas veces. El mecanismo, entonces, no es que los agentes sean peores que las personas. Es que eliminan el momento en que la duda se hacía pública. Y era en ese momento donde el sistema se corregía.

Yo añadiría una consecuencia que el autor no saca. Las preguntas repetidas del equipo eran, sin que nadie lo dijera, el mejor indicador de dónde fallaba la documentación. Si los agentes dejan de preguntar, hay que construir ese indicador de otra manera. Eso es, en el fondo, lo que él llama validación.

Tercera pregunta. ¿Qué evidencia lo sostiene?

Poca, y el autor no lo esconde. Habla desde su experiencia y lo dice con esas palabras. No hay mediciones, ni casos, ni una comparación de antes y después. Cita como ejemplo de sistema independiente de la herramienta un proyecto de Nathan Curtis, que es una referencia conocida en este campo, pero es un ejemplo, no una prueba.

La afirmación más ambiciosa es que la calidad, y no la velocidad, debería guiar los indicadores. El propio autor la presenta como una sospecha fuerte.

Cuarta pregunta. ¿Qué falta?

Faltan tres cosas, a mi juicio.

Falta el coste. Mantener documentación para máquinas, pruebas automáticas y herramientas de consulta es trabajo continuo. El artículo describe el destino y no el peaje.

Falta la excepción. Un sistema que valida y restringe está bien hasta que el caso legítimo no encaja. Con personas, la excepción se negociaba. ¿Quién la negocia con un agente, y cómo se registra para que no se convierta en la nueva norma?

Y falta la pregunta previa. El autor da por hecho que queremos agentes construyendo interfaces a escala. Para muchas organizaciones eso todavía es una decisión abierta, no un punto de partida.

Quinta pregunta. ¿Dónde no se aplica?

Tal como está escrito, el artículo habla a empresas de producto con un equipo dedicado al sistema y con lo que el autor llama fábricas de software. Un equipo de tres o cuatro personas no va a montar un servidor de consulta de componentes ni un conjunto de pruebas no deterministas.

Pero creo que el principio sí baja de escala. Hacer explícitas las decisiones implícitas no necesita infraestructura. Necesita una tarde y un documento. Lo que no baja de escala es la parte de herramientas, y ahí conviene no dejarse impresionar por el vocabulario.

Tampoco se aplica igual a los servicios. En diseño de servicios, buena parte del sistema no son componentes de interfaz. Son tonos, plazos, criterios de atención. Un agente tampoco los adivina, y nadie los tiene escritos en formato alguno.

Sexta pregunta. ¿Cómo encaja con el resto de la semana?

Encaja con Mathieu Poli, que pide escribir las reglas antes de generar la primera pantalla. Y encaja con Arin Bhowmick, que pide a los diseñadores definir cómo se evalúa lo que produce una inteligencia artificial. Cieśla reúne las dos mitades: reglas antes y comprobación después.

Y hay un contraste útil con Jan Miksovsky, que esta semana recuerda que casi nadie observa a personas usando su producto. Una infraestructura perfecta garantiza coherencia. No garantiza que lo coherente sea lo correcto. Un sistema puede impedir toda deriva y reproducir fielmente una mala decisión.

Aplicación para un equipo pequeño.

Tres ideas, de menor a mayor esfuerzo.

La primera es un inventario de lo implícito. Una lista corta de las reglas que todos conocéis y nadie ha escrito. Cuándo se usa una ventana modal y cuándo no. Qué pasa con un texto demasiado largo. Qué va siempre arriba. Escritas como reglas, no como descripciones.

La segunda es para el trabajo con proveedores, y es donde veo más valor. Un proveedor externo se parece a un agente en algo esencial: no estuvo en vuestras conversaciones. Todo lo que vale para una máquina vale para él. Si le entregas componentes sin reglas de uso, recibirás pantallas plausibles y ligeramente equivocadas. Y hoy es muy probable que ese proveedor use agentes, así que tus reglas acabarán siendo leídas por una máquina aunque tú no tengas ninguna.

De ahí sale una práctica concreta. Incluir en el encargo las reglas de uso junto a los componentes, y acordar de antemano cómo se comprueba la entrega. No hace falta nada automático. Basta una lista de verificación de diez puntos que las dos partes conozcan antes de empezar.

La tercera, si trabajáis para terceros. Entregar un sistema de diseño sin sus reglas es entregar la mitad. La otra mitad es lo que el cliente va a necesitar el día que ponga un agente a construir con él.

Qué me llevo.

Llamar infraestructura a un sistema de diseño no es un adorno. Es aceptar que tiene responsables, mantenimiento y fallos con coste. Y la parte que más rinde no es la técnica. Es la más antigua: escribir por qué las cosas son como son, para alguien que no estuvo en la sala.

Si solo vas a hacer una cosa después de escuchar esto, que sea esta. Coge la última entrega de un proveedor que tuviste que corregir, y apunta qué regla no escrita habría evitado cada corrección. Esa lista es el primer capítulo de vuestra infraestructura.

El artículo completo está enlazado en las notas del episodio.
