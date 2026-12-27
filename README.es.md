# Archivo del discurso

Lo que dijeron en público los cinco candidatos principales antes de las elecciones generales del 29 de noviembre de 2026, transcrito, con quién lo dijo y un enlace al segundo exacto de la fuente.

[Abrir el archivo](https://gerritsxd.com/discurso/) | [¿Quién lo dijo?, el juego diario](https://gerritsxd.com/discurso/juego.html) | [English](README.md)

La transcripción es automática y nadie la ha revisado entera. Comprueba siempre la fuente. Cada frase enlaza al original.

## Por qué

El discurso político llega troceado: un corte de 20 segundos en el telediario, un titular, un clip en redes. Casi nadie transcribe los mítines, las entrevistas de radio de las 8 de la mañana ni las ruedas de prensa completas. Este archivo guarda el texto entero para que cualquiera pueda comprobar lo que se dijo.

## Qué ofrece

Hay 215 grabaciones del 1 de septiembre al 9 de noviembre de 2026, unas 140 horas de audio. En 47 de ellas habla un candidato. Son Santiago Abascal, Ada Colau, Alberto Núñez Feijóo, Irene Montero y Pedro Sánchez.

- **Buscador.** Cada resultado dice quién habló, cuándo y qué le habían preguntado.
- **Transcripciones completas** con el nombre de cada hablante.
- **Análisis.** Promesas, cifras, ataques, descalificaciones y posturas de cada candidato, con su cita y su fuente. También hay posibles contradicciones, tono y quién ataca a quién. Lo clasifica un modelo de lenguaje (DeepSeek) y puede equivocarse.
- **Pregunta al archivo.** Escribes una pregunta y recibes una respuesta corta hecha solo con frases del archivo, cada una enlazada.
- **¿Quién lo dijo?** Cinco frases reales al día para adivinar el candidato.
- **Datos abiertos.** Un JSON por grabación en [`data/items`](data/items) y una API de solo lectura (`/discurso/api/search`, `/stats`, `/item/<id>`, `/daily`, `/claims`, `/contradictions`, `/attacks`, `/tone`).

## Cómo funciona

1. Un servidor busca grabaciones nuevas en los canales de los partidos y de La Moncloa, RTVE Play, radios, el Congreso y TV3. No usa subidas anónimas, porque un imitador también puede sonar como el original.
2. Mi PC descarga el audio. Whisper large-v3 escribe las palabras y pyannote marca dónde empieza y acaba cada voz.
3. El programa compara cada voz con las huellas de voz de los candidatos. Solo pone un nombre si la coincidencia es clara. Si no, aparece como «hablante sin identificar».
4. El texto va a una base de datos SQLite con búsqueda, una web estática y una API pequeña.
5. El modelo de lenguaje saca promesas, cifras, ataques y posturas. El código descarta cualquier afirmación cuya cita no esté palabra por palabra en la transcripción. Se quedó con 9.864 y descartó 80.

Todo el trabajo del modelo de lenguaje ha costado 3,75 dólares hasta ahora.

## Qué precisión tiene

**Las palabras.** Comparé una declaración de La Moncloa con su texto oficial y difiere un 11,4 % de las palabras. El texto oficial está editado, así que el error real es menor. Una sola grabación es una prueba pequeña.

**Los nombres.** Claude revisó una muestra aleatoria de 102 intervenciones leyendo cada una en su contexto. 95 estaban bien, 5 estaban bien pero tenían unas palabras de otra voz en un extremo y 2 no se pudieron decidir. Ninguna tenía a la persona equivocada. Nadie las ha comprobado todavía escuchando el audio. El método y sus límites están en [eval/ATTRIBUTION.md](eval/ATTRIBUTION.md).

La primera versión aceptaba una coincidencia desde 0,55 y puso el nombre de Ada Colau a otras dos voces en mítines. El límite ahora es 0,65, y la mejor coincidencia tiene que superar a la segunda por 0,10.

**La cobertura.** Del 5 al 26 de octubre están 80 de las 86 apariciones que conozco. Del 27 de octubre al 9 de noviembre hay como mucho 39 de 76. El archivo termina ahí, así que faltan el final de la campaña y los debates.

## Principios

- El archivo publica texto, marcas de tiempo y enlaces a la fuente. Nunca publica audio ni vídeo.
- Todos los candidatos reciben el mismo trato, en orden alfabético y sin colores de partido.
- La web no tiene cookies ni analítica.
- Las huellas de voz son datos biométricos y no se publican.
- Cualquier error se corrige y queda registrado.

## Cómo ejecutarlo

[docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) explica cada parte y [ARCHITECTURE.md](ARCHITECTURE.md) explica por qué está hecho así. Las ideas pendientes están en [ROADMAP.md](ROADMAP.md). Para transcribir hace falta un PC con una tarjeta NVIDIA.

Lo he hecho con Claude Code.

## Licencias

El código es [MIT](LICENSE). Las transcripciones y los datos son [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las grabaciones pertenecen a sus autores.
