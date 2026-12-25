---
title: "A fondo · La deuda de accesibilidad del código generado"
date: 2026-12-25
order: 2
summary: "Análisis del artículo de Eleanor Hecks en Smashing Magazine sobre la accesibilidad del código generado por inteligencia artificial: qué plantea, seis preguntas y cómo aplicarlo en un equipo pequeño que recibe trabajo de proveedores."
sources:
  - title: "The Accessibility Debt Of Vibe Coding"
    url: "https://smashingmagazine.com/2026/12/accessibility-debt-vibe-coding/"
    author: "Eleanor Hecks (Smashing Magazine)"
    via: "UX Design Weekly"
  - title: "Does accessibility reduce the cost of AI?"
    url: "https://karlgroves.com/does-accessibility-reduce-the-cost-of-ai/"
    author: "Karl Groves"
    via: "UX Collective"
---
A fondo. Hoy, la accesibilidad del código que genera la inteligencia artificial, y la deuda que se acumula cuando se acepta porque se ve bien.

Este episodio no es una lectura del artículo. Es un análisis propio a partir de él. Te cuento en pocas frases qué defiende la autora, y después me hago las preguntas que creo que hay que hacerle. El enlace al original está en las notas, y merece la visita, porque incluye ejemplos de código y enlaces a las técnicas concretas que aquí no tienen sentido en voz alta.

Quién escribe y qué defiende.

La autora es Eleanor Hecks, diseñadora web y directora de la revista Designerly. Publica en Smashing Magazine, y el artículo encabeza esta semana el boletín UX Design Weekly.

Su tesis cabe en una frase. Programar por sensaciones, es decir, aceptar el código generado porque la pantalla se ve bien y responde al ratón, acelera la entrega y acumula una deuda de accesibilidad que alguien pagará después. El motivo, según ella, es de origen. Los modelos aprendieron de una web pública que mayoritariamente incumple las pautas, así que reproducen sus hábitos. Los ejemplos que da son los clásicos: elementos que parecen botones pero no lo son para un teclado ni para un lector de pantalla, campos de formulario sin etiqueta, ventanas emergentes que atrapan el foco o lo pierden, y contraste insuficiente.

Su receta tiene dos mitades. Prevenir, escribiendo reglas de proyecto que obliguen al modelo a usar los elementos nativos y los componentes del sistema de diseño. Y verificar por capas: herramientas automáticas, revisión humana, y pruebas manuales con teclado, zum y lector de pantalla.

Hasta aquí, la autora. Ahora mis preguntas.

Primera pregunta. ¿Es un problema nuevo?

No, y el propio dato que cita lo delata. Según el estudio anual de WebAIM que menciona, más del noventa y cinco por ciento de las páginas de inicio analizadas tienen fallos detectables automáticamente. Esas páginas las escribieron personas, mucho antes de que existiera esta forma de programar. La web ya era inaccesible.

Entonces, qué cambia. En mi lectura, dos cosas. La primera es el volumen: se produce más interfaz, más deprisa, por gente que antes no habría escrito código y que no sabe qué es un árbol de accesibilidad. La segunda me parece más importante. Desaparece el momento en que alguien escribía la etiqueta a mano y podía pensar en ella. Si nadie teclea el botón, nadie decide que sea un botón.

Segunda pregunta. ¿Cuál es exactamente el mecanismo?

La autora da el de los datos de entrenamiento, y es plausible. Pero yo añadiría uno que me parece más decisivo, y es el del criterio de aceptación. Quien genera una pantalla la juzga mirándola y haciendo clic. Y la accesibilidad es, casi por definición, lo que no se ve ni se nota con el ratón. Un falso botón y un botón de verdad son idénticos a la vista. Así que el circuito de revisión más habitual es ciego justo a este tipo de fallo.

Tercera pregunta. ¿Qué evidencia lo sostiene, y quién tiene interés?

Aquí hay que leer con cuidado. El artículo está lleno de cifras, pero casi ninguna mide lo que la tesis afirma. El dato de WebAIM habla de la web en general. Un estudio sobre millones de líneas de código habla de cuánto código se reescribe al poco de escribirse, no de accesibilidad. La evidencia directa de que el código generado sale inaccesible es un caso de estudio de Deque, una empresa que vende herramientas y servicios de accesibilidad. Y uno de los porcentajes sobre usuarios jóvenes procede de la propia revista de la autora.

Nada de esto hace falsa la tesis. Mi impresión es que es cierta. Pero es una tesis sostenida por plausibilidad y por un caso, no por una medición comparativa. Nadie nos dice si el código generado es peor que el que escribe una persona con prisa, o simplemente igual de malo y más abundante.

Esta semana tenemos un contrapunto perfecto. Karl Groves, especialista en accesibilidad, publica una revisión dura de un informe de la Fundación ONCE que prometía decenas de miles de euros de ahorro gracias a la accesibilidad. Groves muestra que la cifra salía de supuestos no medidos. Me parece la actitud correcta: defender la accesibilidad y exigirle los mismos números honestos que a todo lo demás.

Cuarta pregunta. ¿Qué no se pregunta la autora?

Dos cosas. La primera, el diseño. Todo el artículo sitúa el problema en el código. Pero el contraste, el orden de lectura, el tamaño de las zonas táctiles o lo que debe decir un texto alternativo se deciden antes, en el diseño y en el contenido. Si la maqueta ya nace con texto gris claro sobre blanco, ninguna regla de proyecto lo salva.

La segunda, quién paga la deuda. La palabra deuda sugiere que la paga el equipo, con trabajo de corrección. En realidad, mientras no se corrige, la pagan las personas que no pueden completar un trámite. La autora menciona el riesgo legal y las ventas perdidas. Echo en falta a la persona concreta.

Quinta pregunta. ¿Funcionan las reglas en el prompt?

La autora confía bastante en ellas. Yo confío a medias. Decirle al modelo que use elementos nativos y componentes existentes mejora el punto de partida, y cuesta poco. Pero una instrucción no es una comprobación. Es la misma lección de Arin Bhowmick en el otro episodio de hoy: una regla que vive en la conversación se puede perder. La que vive en el producto, no. Aquí el equivalente es que el sistema de diseño tenga componentes accesibles ya resueltos, y que una prueba automática bloquee la entrega si aparece un patrón prohibido.

Y aun así queda el techo que ella misma cita. Según una auditoría del gobierno británico, las herramientas automáticas detectan entre poco más de una décima parte y cuatro de cada diez problemas. El resto exige a una persona con un teclado.

Sexta pregunta. ¿Qué cuesta de verdad?

Menos de lo que se teme, si se acota. Una pasada de teclado por un flujo principal lleva unos minutos. Hacer zum al doscientos por cien, segundos. Lo caro es el lector de pantalla, porque exige práctica para interpretarlo, y lo caro de verdad es arreglar tarde. Por eso el coste real no es la prueba. Es decidir quién la hace, cuándo, y qué pasa si falla.

Aplicación para un equipo pequeño.

Pienso en un equipo de experiencia de usuario y diseño de servicios, que además encarga desarrollo a proveedores externos.

Primero, hacia dentro. Los prototipos generados con inteligencia artificial son ya moneda corriente. Conviene tratarlos como lo que son, bocetos, y no dejar que su código pase a producción sin revisión. El riesgo no es el prototipo. Es que alguien lo aproveche.

Segundo, hacia el proveedor. Es muy probable que vuestros proveedores ya generen parte del código con estas herramientas, lo digan o no. No hace falta prohibirlo ni preguntarlo. Hace falta que el criterio de aceptación no dependa de cómo se escribió. Yo pondría en el encargo tres condiciones verificables por vosotros mismos, sin ser desarrolladores. Que los flujos principales se completen solo con teclado y con el foco siempre visible. Que todos los campos tengan etiqueta permanente. Y que el proveedor entregue el resultado de una herramienta automática, sabiendo ambas partes que eso es el suelo y no el techo.

Tercero, hacia el sistema de diseño. Si existe una biblioteca de componentes, cada componente accesible resuelto una vez es un fallo que ya no se puede generar mal mil veces.

Cierre.

Me llevo una idea que no es exactamente la de la autora. El problema no es que la máquina escriba código inaccesible. Es que lo validamos con los ojos y el ratón, que son justo los dos instrumentos que no lo detectan.

La acción para probar esta semana. Coge la última pantalla o servicio que os haya entregado un proveedor, aparta el ratón, y completa la tarea principal solo con el tabulador, las flechas, intro y escape. Diez minutos. Apunta dónde te pierdes. Ese papel es vuestro primer criterio de aceptación.

El artículo original está en las notas, con los ejemplos de código y las referencias a las pautas.
