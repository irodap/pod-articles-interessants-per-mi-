---
title: "A fondo · La deriva en los sistemas de diseño cuando escribe un agente"
date: 2026-12-13
order: 1
summary: "Análisis del artículo de TJ Pitre en el blog de Figma: qué plantea, cinco preguntas incómodas y cómo aplicarlo en un equipo pequeño."
sources:
  - title: "How To Prevent Drift in Your Design System"
    url: "https://www.figma.com/blog/how-to-prevent-drift-in-your-design-system/"
    author: "TJ Pitre"
    via: "UX Design Weekly"
---
A fondo. Hoy, la deriva en los sistemas de diseño cuando quien escribe el código es un agente de inteligencia artificial.

Este episodio no es una lectura del artículo. Es un análisis propio a partir de él. Primero te cuento en pocas frases qué defiende el autor, y después me hago las preguntas que creo que hay que hacerle. El enlace al original está en las notas, y te recomiendo leerlo.

El artículo es de TJ Pitre, que trabaja en Figma en la intersección entre inteligencia artificial y sistemas de diseño, y lleva más de quince años metido en sistemas de otros. Su punto de partida es que un agente puede entregar una interfaz que se ve bien y que, sin embargo, ha roto por dentro lo que hace mantenible un sistema: un color que debía ser un token y ahora es un valor escrito a mano, un botón reconstruido desde cero en lugar de importado, una instancia desvinculada de su componente. Eso es lo que llama deriva. Su receta tiene tres partes: darle al agente el contexto y las razones de cada regla, obligarle a reutilizar lo que ya existe, y comprobar el resultado tanto en el archivo de diseño como en el código.

Hasta aquí, el artículo. Ahora, las preguntas.

Primera pregunta. ¿Es este un problema nuevo, o es el de siempre con otro nombre?

Mi respuesta es que es el de siempre, pero acelerado. La deriva existía mucho antes de los agentes. Cualquiera que haya mantenido un sistema de diseño ha visto colores escritos a mano, componentes duplicados y variantes inventadas por un equipo con prisa. Lo que cambia es la velocidad y el volumen. Una persona que se salta el sistema produce una pantalla desviada. Un agente mal orientado produce veinte en una tarde, todas con buen aspecto. Y ese buen aspecto es justo lo que hace peligroso el asunto, porque la revisión visual, que era la red de seguridad habitual, deja de servir. El propio autor lo admite cuando dice que un botón copiado puede ser idéntico a simple vista al componente compartido y ser, en realidad, otra implementación.

Segunda pregunta. ¿Qué es exactamente lo que hay que escribir para que un agente no se desvíe?

Aquí está, para mí, la aportación más útil. Pitre separa el contexto en cinco capas: qué significa cada token, qué componentes existen y con qué variantes, cómo se combinan entre sí, qué política de producto aplica, y qué convenciones sigue ingeniería. Lo interesante es que solo las dos primeras suelen estar documentadas. Las otras tres viven en la cabeza de la gente. Que en un diálogo haya una única acción principal, o que una acción destructiva pida confirmación, son reglas que un equipo conoce y casi nunca escribe. Un agente no puede adivinarlas.

Mi lectura es que esto invierte la prioridad de la documentación. Durante años hemos documentado el qué, es decir, el catálogo. Ahora lo que más rinde es documentar el porqué. Y eso tiene una consecuencia práctica: quien mejor puede escribirlo no es quien construye los componentes, sino quien toma las decisiones de diseño.

Tercera pregunta. ¿Hasta dónde se puede automatizar la vigilancia?

El artículo propone convertir los errores repetidos en comprobaciones automáticas: tipos que rechazan valores no admitidos, reglas que detectan colores escritos a mano, pruebas que verifican el comportamiento con teclado. Me parece el consejo más sólido, porque no depende de la buena voluntad de nadie.

Pero conviene ver el límite, y el autor lo reconoce. Una prueba puede confirmar que un diálogo recibe el foco. No puede decir si interrumpir a la persona en ese momento era lo correcto. Dicho de otro modo, se puede automatizar la coherencia, no el criterio. Si un equipo cree que con las comprobaciones ya tiene resuelta la calidad, ha confundido las dos cosas.

Hay además una trampa técnica que el texto menciona y que merece atención: en algunos procesos de compilación los tokens se convierten en valores literales. Ver un color escrito a mano en el resultado final no demuestra que el origen haya perdido el token. Hay que mirar el código fuente, no lo compilado.

Cuarta pregunta. ¿Qué evidencia sostiene todo esto?

Aquí hay que ser honesto. El artículo se apoya en la experiencia del autor y en ejemplos, no en datos. No hay cifras sobre cuánta deriva se evita ni cuánto cuesta el esfuerzo de documentar. Además, está publicado en el blog de una empresa que vende las herramientas que hacen posible lo que recomienda. Eso no invalida el argumento, que me parece razonable, pero sí obliga a tratarlo como una buena hipótesis de trabajo y no como una conclusión probada.

Quinta pregunta. ¿Cómo se aplica esto en un equipo pequeño, y más aún si el sistema lo usan terceros?

El autor da la respuesta correcta para empezar: no intentes documentar toda la biblioteca. Coge un componente, audítalo, dale al agente sus dependencias, genera un ejemplo pequeño y observa dónde falla.

Yo añadiría tres ideas.

La primera, elegir ese componente con intención. No el más sencillo, sino el que más se usa mal hoy. Si ya sabes dónde se desvían las personas, ahí se desviará también el agente.

La segunda, pensar en quién consume el sistema. Cuando un sistema de diseño lo utilizan proveedores externos o equipos de otras organizaciones, no controlas sus herramientas ni sus agentes. En ese caso, las razones escritas y las comprobaciones automáticas dejan de ser una mejora y pasan a ser la única forma de gobierno que escala. Se convierten, en la práctica, en parte de lo que se entrega.

La tercera, medir antes de invertir. Como el artículo no trae datos, tiene sentido generar los tuyos: cuántas desviaciones aparecen en ese primer componente antes y después de escribir sus reglas. Con eso sabrás si el esfuerzo compensa para el resto.

Y para cerrar, lo que me llevo.

Un sistema de diseño ya no tiene un único tipo de lector. Lo leen personas y lo leen agentes, y los agentes no rellenan los huecos con sentido común. Lo que no está escrito, para ellos no existe. Eso convierte el trabajo menos vistoso del sistema, que es explicar por qué las cosas son como son, en el más rentable.

Si solo vas a hacer una cosa después de escuchar esto, que sea elegir un componente y escribir, en media página, las tres reglas que todo el equipo conoce y nadie ha puesto por escrito.

El artículo completo está enlazado en las notas del episodio.
