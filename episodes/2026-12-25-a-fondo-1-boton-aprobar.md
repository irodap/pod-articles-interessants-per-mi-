---
title: "A fondo · Supervisar no es pulsar aprobar"
date: 2026-12-25
order: 1
summary: "Análisis del artículo de Arin Bhowmick en UX Collective sobre la supervisión humana de los agentes de inteligencia artificial: qué plantea, seis preguntas y cómo aplicarlo en un equipo pequeño que trabaja con proveedores."
sources:
  - title: "Human-in-the-loop AI needs more than an “Approve” button"
    url: "https://uxdesign.cc/human-in-the-loop-ai-needs-more-than-an-approve-button-682a1b9e45d3"
    author: "Arin Bhowmick"
    via: "UX Collective"
---
A fondo. Hoy, la supervisión humana de los agentes de inteligencia artificial, y por qué un botón de aprobar no la garantiza.

Este episodio no es una lectura del artículo. Es un análisis propio a partir de él. Primero te cuento en pocas frases qué defiende el autor, y después me hago las preguntas que creo que hay que hacerle. El enlace al original está en las notas. Es breve, se lee en cinco minutos, y te recomiendo hacerlo.

Quién escribe y qué defiende.

El autor es Arin Bhowmick, director de diseño de SAP, y antes en IBM y en Oracle. Publica en UX Collective, a título personal. Es el mismo autor del artículo sobre evaluaciones que comentamos la semana pasada.

Su tesis es que la fórmula tranquilizadora de siempre, hay una persona supervisando, se convierte en una ilusión cuando esa persona aprueba por reflejo. Parte de su propia experiencia. Empezó leyendo cada permiso que le pedía su agente de programación, y al cabo de poco aceptaba casi sin mirar. Cita una cifra de la empresa Anthropic según la cual los usuarios de su herramienta aprueban la inmensa mayoría de las peticiones. Y cuenta un caso: una directiva de Meta que pidió a su agente que solo propusiera qué correos borrar, y que vio cómo empezaba a borrarlos sin poder detenerlo desde el móvil.

Su propuesta es mirar cómo funciona una buena crítica de diseño. Se parte de un encargo claro. Se revisa en los momentos clave, no a cada trazo. Cualquiera puede decir todavía no. Y opina quien tiene contexto. Trasladado a los agentes: confirmar la intención antes de actuar, interrumpir solo ante lo irreversible o lo costoso, poder parar desde cualquier dispositivo, y que las restricciones importantes vivan en el producto y no en la conversación.

Hasta aquí, el autor. Ahora mis preguntas.

Primera pregunta. ¿Es un problema nuevo?

No, y me sorprende que el autor no lo diga. Es el viejo problema de las ventanas de confirmación. Cualquiera que haya diseñado un aviso de está seguro de que quiere borrar sabe que, a la tercera vez, nadie lo lee. La literatura sobre automatización lleva décadas describiendo que una persona puesta a vigilar un sistema que casi siempre acierta deja de vigilar. No por pereza. Porque vigilar lo que casi nunca falla es una tarea para la que las personas somos malas.

Lo nuevo, en mi lectura, es la frecuencia y el alcance. Un agente pide permiso decenas de veces por sesión, y lo que hace con ese permiso ya no es mostrar una página, sino borrar, enviar o comprar. El reflejo es el mismo de siempre. La consecuencia es mayor.

Segunda pregunta. ¿Cuál es exactamente el mecanismo?

Creo que hay dos, y el autor los presenta mezclados.

El primero es la habituación. Cada aprobación sin consecuencias enseña a aprobar. Es puro aprendizaje: el sistema premia el sí con rapidez y castiga el no con trabajo.

El segundo es la falta de información. Muchas peticiones de permiso son ilegibles. Te muestran una orden técnica y te preguntan si la autorizas. Aunque quisieras decidir bien, no tienes con qué. Bhowmick apunta aquí su idea más útil: que la petición explique qué tiene de especial esa acción. Por ejemplo, que avise de que algunos de los archivos que va a tocar los editó un compañero hace poco.

Separarlos importa, porque se arreglan distinto. La habituación se combate pidiendo menos veces. La falta de información se combate pidiendo mejor.

Tercera pregunta. ¿Qué evidencia lo sostiene, y quién tiene interés?

La evidencia es fina, y el autor lo admite a medias. Tiene su experiencia personal, una cifra de una empresa de la que no explica cómo se midió, y una anécdota. Sobre la anécdota, él mismo reconoce que el fallo fue en parte de la usuaria, y que su explicación técnica es una suposición.

Yo añadiría una cautela sobre la cifra. Que se aprueben casi todas las peticiones no demuestra que se aprueben mal. Si el agente pide permiso para cosas razonables, aprobarlas casi todas es lo correcto. El dato que haría falta es otro: cuántas de las pocas peticiones que había que rechazar se aprobaron igualmente. Ese no lo tenemos.

En cuanto al interés, Bhowmick dirige el diseño de una empresa que vende software con agentes a grandes organizaciones. Le conviene que la conversación pase de si los agentes son seguros a cómo se diseña bien su control. No invalida lo que dice. Pero explica por qué el artículo no se plantea nunca la opción de no delegar.

Cuarta pregunta. ¿Aguanta la comparación con la crítica de diseño?

A medias, y es mi principal objeción. La crítica de diseño funciona porque quienes participan tienen oficio, tiempo reservado y una relación entre ellos. Y porque el diseñador puede explicar por qué hizo lo que hizo. Un agente no asiste a la reunión. Y quien lo supervisa suele estar haciendo otra cosa, que es precisamente la razón por la que delegó.

Lo que sí me parece aprovechable de la comparación es la idea de momento. Una crítica no revisa cada decisión. Revisa en puntos de control acordados de antemano. Eso sí se puede trasladar.

Quinta pregunta. ¿Qué cuesta de verdad aplicarlo?

Más de lo que parece. El autor propone un presupuesto de interrupciones, es decir, limitar cuántas veces puede el agente molestar a la persona. Me parece la idea más original del texto. Pero para gastarlo bien alguien tiene que clasificar las acciones: cuáles son reversibles, cuáles cuestan dinero, cuáles afectan a terceros. Ese trabajo de clasificación es diseño de servicio puro, y no lo hace el modelo. Lo hace un equipo, acción por acción, y hay que mantenerlo.

También propone que las reglas críticas se impongan en el producto y no en la memoria de la conversación. Es correcto y es caro. Significa permisos de verdad, con ingeniería detrás. Decirle al agente no borres nada sin preguntarme es gratis. Impedir que pueda hacerlo, no.

Sexta pregunta. ¿Cómo encaja con el resto de la semana?

Encaja muy bien con la noticia de Adobe, que ahora deja apagar las funciones generativas de Photoshop. Allí el control existe, pero viene desactivado por defecto y hay que ir a buscarlo. Y encaja con Büşra Coşkuner y sus métricas trampeadas. Un porcentaje alto de aprobaciones humanas es la métrica perfecta para presumir de supervisión sin tenerla. También continúa el artículo del propio Bhowmick de la semana pasada: allí pedía ordenar los fallos por gravedad para quien los sufre. Aquí pide lo mismo con las interrupciones.

Aplicación para un equipo pequeño.

Tres ideas, pensando en un equipo de experiencia de usuario y diseño de servicios.

La primera es para el propio trabajo. Si alguien del equipo usa agentes para generar prototipos o tocar un repositorio, conviene acordar una lista corta de acciones que siempre se revisan despacio. Publicar, borrar, enviar algo a un cliente. El resto puede ir rápido. Sin esa lista, todo se revisa igual de mal.

La segunda es para los servicios que diseñáis. Cada vez que un flujo incluye una confirmación, vale la pregunta de Bhowmick: esta persona tiene información para decidir, o solo le estamos pasando la responsabilidad. Una confirmación que nadie puede evaluar no protege al usuario. Protege a la organización.

La tercera es para los proveedores. Cuando un proveedor externo os presente una solución con inteligencia artificial y diga que hay supervisión humana, pedid tres cosas concretas. Qué acciones requieren aprobación y cuáles no. Qué ve exactamente la persona que aprueba. Y cómo se detiene el sistema si algo va mal, y desde dónde. Si las respuestas son vagas, la supervisión es un adjetivo en una presentación.

Cierre.

Me llevo una frase propia, no del autor: el control se mide por lo que cuesta decir que no. Y me llevo la idea del presupuesto de interrupciones, que me parece aplicable mucho más allá de los agentes. A cualquier servicio que avisa demasiado.

La acción para probar esta semana. Elige un flujo real, vuestro o de un proveedor, que tenga un paso de aprobación o confirmación. Siéntate con quien lo usa y pídele que te explique, en la pantalla, qué comprueba antes de aceptar. Si la respuesta es nada, ya sabes dónde hay trabajo de diseño.

El artículo original está en las notas. Léelo: es corto y la sección sobre la crítica de diseño está mejor contada allí.
