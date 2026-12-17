# Estrategia técnica de iluminación, audio y cámara del set de grabación

**Proyecto:** Creación de contenido para la web de miniherramientas, curiosidades y experimentos digitales  
**Actualización:** 4 de noviembre de 2026  
**Estado del equipo:** softbox, reflector, micrófono y trípode de cámara comprados; dos móviles disponibles; una o dos luces RGB de fondo pendientes  
**Uso:** referencia técnica y operativa para producir vídeos verticales en TikTok, Instagram Reels y YouTube Shorts.

> **Origen de los datos:** las especificaciones de los equipos proceden de las fichas y detalles facilitados por el creador en la conversación. **No constituyen una verificación independiente del fabricante.** Las posiciones, distancias, ajustes y criterios de grabación son recomendaciones técnicas para probar en el espacio real. Se distinguen expresamente los datos confirmados por el usuario de las capacidades o accesorios que siguen sin verificarse.
>
> **Cambio respecto a la versión anterior:** ahora se conocen el modelo exacto y las especificaciones del softbox, reflector y trípode, las características declaradas del micrófono y los **dos teléfonos** disponibles. Este documento sustituye las menciones genéricas anteriores.

---

## Configuración vigente (2026-11-19)

> **Lee esto primero.** Resume lo probado con Ale y manda sobre las secciones de abajo donde no coincidan. **Desde el 2026-11-26 la cámara principal es el Galaxy S24+ en Log**; el POCO F5 queda como respaldo o segunda cámara.

**Por qué importa:** en los vídeos profesionales, la mayor parte del look sale de la luz y de la cámara; el color en edición solo pule. El S24+ graba en **Log de 10 bits** (más margen para corregir); el POCO F5, en 8 bits y sin Log.

### Cámara: Galaxy S24+, modo Pro de vídeo en Log (desde 2026-11-26)

**Calibración del 2026-11-26** (`videos/calibracion/20261126_193840.mp4`, 13 s, medida con ffprobe y signalstats):

| Dato medido | Valor | Lectura |
|---|---|---|
| Formato | HEVC Main 10, 10 bits 4:2:0, 3840×2160 (vertical por rotación), Rec.2020, curva sin etiquetar (Log de Samsung) | Correcto para Log. Sin etiqueta de curva: hay que convertirlo a mano en edición |
| Fps | 60 nominales, **variable** (media 59,4) | Al editar, conformar a fps constantes |
| Bitrate | ≈ 143 Mb/s (≈ 1 GB por minuto) | Prever espacio en el celular y en el PC |
| Exposición (código 10 bits, 0–1023) | Cara ≈ 499 (≈ 49 %), pared ≈ 502, camiseta ≈ 340–365, máximo ≈ 880 | Bien expuesto para Log: nada quemado ni aplastado |
| Separación | **Cara y pared con el mismo brillo** | Falta contraste: la cara no se despega del fondo |
| Luz en la cara | Plana, los dos lados casi iguales | El softbox está demasiado frontal y alto |
| Parpadeo | Brillo medio estable fotograma a fotograma (sin oscilación) | Esta luz no parpadea con 1/60, pero no conviene fiarse con otras |
| Movimiento | Manos borrosas al moverse | 1/60 a 60 fps es obturación de 360°: movimiento «pastoso» |
| Encuadre | Softbox dentro de cuadro arriba a la izquierda, techo y lámpara visibles | Normal: el set es pequeño y el softbox no puede salir. Se quita con el recorte de 1,5× en edición |
| Enfoque automático | Nítido en ojos y gafas | Vale mientras nadie cruce por delante |
| Audio | AAC estéreo 48 kHz del propio archivo | Confirmar que entra por el receptor DJI |

| Ajuste | Valor | Por qué |
|---|---|---|
| Resolución y fps | **4K a 30 fps**, lente **1×**, Log activado | 30 fps es el estándar del canal; 60 solo para B-roll a cámara lenta |
| Obturación | **1/50** (a 30 fps); si se graban 60 fps, **1/100** | Red de 50 Hz: sin riesgo de parpadeo y movimiento natural (180°) |
| ISO | **50** (base); subir solo si la cara queda por debajo de ≈ 45 % | En Log, el ruido aparece al levantar sombras en edición |
| Balance de blancos | **5600 K manual** | Coincide con el softbox; la medición da una piel neutra-cálida y pared apenas fría |
| Enfoque | Automático en el set; manual si alguien cruza o se pone un objeto delante | En la prueba fue nítido |
| Exposición objetivo | Cara ≈ 45–55 % en Log; nada por encima de ≈ 90 % | Comprobar con el histograma y la cebra del modo Pro |
| Estabilización y HDR10+ | Desactivados | En trípode no hacen falta; HDR10+ no se usa con Log |
| Ubicación | Desactivada | Los originales no deben llevar las coordenadas de casa |

**Luz con el S24+:** mismo set, pero el softbox **más de lado (45–60°) y más cerca de la cara**, y la pared más oscura que la cara (alejarse de ella o bajar la luz que la toca). Objetivo: en Log, pared al menos ≈ 10 puntos por debajo de la cara.

**Encuadre con el S24+:** el softbox, el techo, la lámpara, la estantería, el enchufe de la izquierda y los **tubos del zócalo** salen siempre en la toma completa y no hay sitio para sacarlos: se quitan en edición con un recorte. En la toma completa (2160×3840) quedan libres solo la franja vertical **y ≈ 1060–3420** (por encima, techo; por debajo, tubos y suelo) y, en horizontal, lo que dejan el softbox y el enchufe a la izquierda y la estantería y el reflector a la derecha (x ≈ 1880 o más). Por eso el recorte es de **≈ 1,64×, no 1,5×**: ventana de **1316×2340 desde y = 1070**, escalada a 1080×1920.

- **Ventana vigente: x = 540** (2026-11-26, cuarta calibración). Mete **el cuadro de la pared entero** con margen a la derecha y deja a Ale un poco a la izquierda del centro, con el cuadro en el lado libre. Comprobada en los segundos 3, 13 y 24: sin techo, softbox, tubos, reflector ni estantería.
- Ventana anterior, x = 360 (tercera calibración): centraba a Ale pero cortaba ≈ 1/5 del cuadro por la derecha.
- Ale se coloca **siempre en el mismo sitio** (cinta en el suelo). Con x = 540 la oreja derecha queda a muy poca distancia del marco: si se mueve hacia el cuadro, se rozan; unos centímetros hacia el softbox le dan aire.
- No se puede subir el cuadro (el techo no deja) ni abrir más el recorte (techo y tubos). Si se mueve el trípode, el softbox o el cuadro, se repite la medición con 5 s de prueba. Los acercamientos en frases clave parten de esta ventana, nunca hacia menos zoom.

**Celular sin LUT:** la app de cámara del S24+ (sin actualizar, y no se puede actualizar) no muestra ni aplica LUT. Se graba en Log, se ve gris en la pantalla y **se juzga la exposición con el histograma**, no con el aspecto. El LUT se aplica solo en el PC, al editar.

**Color en edición:** el Log se ve gris y lavado: es normal. Dos caminos, los dos con LUT de `marca/color/` (ver su README):
- **Un paso (recomendado):** `estudio_log_v03.cube` directamente sobre el Log. Incluye la conversión oficial de Samsung y el look de estudio.
- **Dos pasos:** `samsung_log_a_rec709_v1.0.cube` (oficial, descargado por Ale el 2026-11-26) y encima `estudio_v03.cube`, si se quiere corregir la exposición entre medias.
El LUT «cine cálido» es para tomas Rec.709 del POCO F5: nunca directo sobre el Log ni encima de «estudio». Confirmar antes de editar que CapCut abre el HEVC de 10 bits en el PC.

**Segunda calibración (2026-11-26, `20261126_195413 (2).mp4`, 59 s):** 4K a **30 fps** (variable, media 29,99), ≈ 96 Mb/s, Log 10 bits. Tras el LUT de Samsung (RGB 0–255): cara ≈ 138/117/105, pared ≈ 105/116/124 y 116/127/129, camiseta ≈ 48/55/75. La pared sigue **tan clara como la cara y algo azul**, (el softbox y la lámpara en cuadro son normales: se van con el recorte). Con `estudio_log_v01`: cara ≈ 144/115/95, pared ≈ 103/111/112 (neutra), negros más densos. El LUT gana un poco de separación, pero **la separación de verdad sigue siendo de luz**: softbox más de lado y más cerca de la cara (aunque siga en la toma completa), pared más lejos o con menos luz.

**Tercera calibración (2026-11-26, `20261126_201512.mp4`, 26 s):** 4K a 30 fps, Log 10 bits, ≈ 96 Mb/s. Softbox **más grande en cuadro, más de lado y más cerca**: ahora la luz tiene volumen. Tras `estudio_log_v01` y el recorte (RGB 0–255): mejilla iluminada ≈ 202/162/135, mejilla en sombra ≈ 108/93/77, pared ≈ 109/117/121 y 113/122/119. **La cara ya queda claramente por encima de la pared** (≈ 170 frente a ≈ 117 de luminancia) y el lado de sombra marca el volumen. Esta posición de softbox es la de referencia. **Luces de la cara, medidas en todo el clip** (131 fotogramas, zona de cara y pelo): en Log, solo el 0,006 % de los píxeles toca el techo del sensor (≈ 800 en 10 bits, medido en el softbox), y son reflejos de las gafas: **la cara no está quemada en origen**. Tras `estudio_log_v01`, ningún píxel llega a 250, pero el **canal rojo de la frente y del puente de la nariz** (lado del softbox) sube a 240–249: la piel iluminada (p90 de luminancia ≈ 208, p99 ≈ 219) está al borde. Es cosa del LUT (piel +4 % de brillo y más cálida), no de la exposición: la v02 del LUT debe frenar las luces de la piel.

**Cuarta calibración (2026-11-26, `20261126_205116.mp4`, 27 s) y LUT estudio v02:** 4K a 30 fps, Log 10 bits. La luz quedó **más frontal que en la tercera**: con el LUT oficial, frente ≈ 152/133/117, mejillas ≈ 129/114/109 y 96/90/85, pared ≈ 108/118/127 (fría). La cara apenas se separa de la pared: **la posición de referencia sigue siendo la de la tercera toma**. Medición de la cara en todo el clip (81 fotogramas, 3 por segundo; píxeles con algún canal ≥ 240 · luminancia de piel p50/p99):

| LUT | Cuarta toma | Tercera toma (luz lateral) |
|---|---|---|
| Oficial de Samsung | 0,004 % · 139/199 | — |
| estudio v01 | 0,030 % · 134/206 | **1,25 %** · 133/218 |
| **estudio v02** | **0 %** · 150/208 | **0 %** · 144/215 |

La v02 aclara la piel y, aun así, no deja ninguna luz al borde: el hombro de la curva la comprime. Probados también los 12 LUT Cine oficiales de Samsung: son looks de película, no de estudio (ver `marca/color/README.md`).

**Frente brillante y LUT v03 (2026-11-26):** tras ver los renders de la cuarta toma, Ale prefiere el look de v01, pero nota la frente sobreexpuesta. Medido en el segundo 13: no está quemada (ningún canal llega a 250), pero **la frente queda ≈ 60 puntos por encima de la mejilla** (v01: 215/173/131 frente a 135/112/99; ya pasa con el LUT oficial: 201/168/141 frente a 129/114/109). Es **luz**: el softbox alto y de frente pega de lleno en la frente, y la piel brilla. En el set: softbox a la altura de la frente o un poco más arriba, inclinado y con el borde hacia la cara (feathering), más de lado como en la tercera toma, y **polvo matificante** en frente y nariz. En color, `estudio_v03` (look de v01 con las luces de la piel comprimidas) deja la frente en ≈ 196/159/122 sin tocar el resto.

### Cámara: POCO F5, modo Pro de vídeo (respaldo)

| Ajuste | Valor | Por qué |
|---|---|---|
| Resolución y fps | **4K a 30 fps**, lente **W (1×)** | El 4K deja margen para recortar 1,5–2× en edición (el vídeo final es 1080×1920); el UW deforma la cara |
| Obturación | **1/50 fija** | Red de 50 Hz en España: sin parpadeo y movimiento natural. No se toca para exponer |
| ISO | **El más bajo que deje la cara bien expuesta: 100–400** | ISO 400 sigue siendo aceptable; por encima de 800 la piel se ve «encerada» por la reducción de ruido |
| Balance de blancos | **5600 K manual** en el set (softbox de 5700 K) | Fuera del set (luz de oficina, ≈ 3000–4000 K) 5600 K sale naranja: allí, automático |
| Enfoque | **Manual** sobre los ojos, con **pico de enfoque** | El automático va y viene con las manos. Si no hay quien ayude, automático (la prueba del 2026-11-19 se hizo así) |
| EV | 0 | — |
| Herramientas | **Histograma** y **Verificar exposición** activados | La cara, en la parte media-alta del histograma; sin rayas en frente ni nariz; la pared, más oscura que la cara |

**Ajustes de la app de cámara (engranaje):**
- **Tasa de fotogramas automática: desactivada.** Con poca luz bajaría los fps.
- **Estabilización de imagen: desactivada** en trípode.
- **Anti bandas: 50 Hz.**
- **Conservar los ajustes: activado** para el modo Pro (todas las sesiones igual).
- **Codificador:** H.264 por defecto; H.265 da algo más de calidad solo si CapCut lo abre en el PC (probar 5 s antes).
- **Guardar información de ubicación: desactivada** (los originales llevarían las coordenadas de casa).

**Exposición, en este orden:** (1) acercar el softbox a la cara; (2) reflector plateado al otro lado; (3) subir el ISO hasta 400; (4) la obturación no se toca. **No grabar oscuro para aclarar después:** en 8 bits salen ruido, escalones en la pared y piel sin detalle. Si con ISO 400 y el softbox a 60 cm sigue oscuro, el límite es la potencia de la luz (bombilla más potente o segunda luz: compra que decide Ale; comprobar antes que el portalámparas la admite).

### Luz y posiciones

| Elemento | Posición |
|---|---|
| **Cámara** | A la altura de los ojos y **recta** (inclinarla mete techo o suelo), a **1–1,2 m** de Ale |
| **Softbox** | De lado, **45–60°** respecto a la cámara, un poco por encima de los ojos e inclinado hacia abajo, a **50–70 cm de la cara** (no de la cámara). En vertical, con el borde apuntando a la cara (*feathering*): luz más suave y menos luz en la pared |
| **Reflector** | Lado contrario, fuera de cuadro: cara **negra** para más volumen o **blanca** para algo más suave |
| **Luz azul o RGB** | Detrás de Ale, del lado contrario al softbox, apuntando a pelo y hombros (separa la camiseta negra y el pelo oscuro del fondo) |
| **Fondo** | Ale a **1 m o más** de la pared; **no acercarse a la pared**. La pared, más oscura que la cara. Un punto de luz cálida o un objeto (planta, estantería) rompe la pared lisa |

### Encuadre: grabar abierto y recortar en edición

Se encuadra **más abierto** de lo que se quiere ver: si en los bordes de la toma 4K salen techo, suelo o el borde del softbox, Claude recorta en edición (del pecho a un poco por encima de la cabeza). Un recorte de 1,5× todavía deja margen para acercamientos en las frases clave. **Antes de cada sesión:** grabar 5 s con los ajustes y pasarlos a Claude, que dice qué recorte tendrá el vídeo y si algo cae dentro; si cae, se mueve el softbox (más de lado o más alto), no la persona.

### Color en edición

- Color en edición: **sin filtro por defecto** (EDICION → Color); el look B queda como referencia de lo probado.
- En prueba: el LUT **«cine cálido» v02** para tomas Rec.709 del celular (`marca/color/`; ver su README). Probado solo en una toma de oficina subexpuesta; falta probarlo en el set. No se aplica encima del look B (se suman).

## 1. Inventario consolidado

| Equipo | Modelo / dato identificado | Estado | Función principal |
|---|---|---|---|
| Luz principal | **PULUZ PU5070EU**, softbox **50 × 70 cm**, bombilla **LED E27 30 W, 5700 K, CRI 90**; adquirido en Goodio | **Comprado** | Luz suave principal (*key light*) del rostro y torso |
| Soporte de luz | Trípode incluido en PULUZ PU5070EU, altura **54–200 cm**, cabezal/orientación hasta **270°** (según descripción aportada) | **Incluido / comprado** | Posicionar el softbox independientemente de la cámara |
| Control pasivo de luz | **PULUZ PU5111**, reflector plegable circular **5 en 1, Ø 60 cm**; adquirido en Goodio | **Comprado** | Rellenar o recortar sombras; también difundir luz |
| Micrófono | **DJI Mic Mini 2**, kit **1 TX + 1 RX estándar**, según denominación de compra comunicada | **Comprado** | Captación inalámbrica de voz |
| Trípode de cámara | **K&F Concept S254A3 + BV01**, referencia **KF09.154**, hasta **172 cm** | **Comprado** | Fijación del móvil, encuadres verticales y estabilidad |
| Móvil principal sugerido | **Samsung Galaxy S24+** | **Ya no disponible** (2026-11-19) | Cámara A, preferida para plano principal |
| Móvil secundario sugerido | **Xiaomi POCO F5** | **Disponible** | Cámara B, segundo plano o toma auxiliar |
| Luz de ambiente 1 | Lámpara LED RGB / RGBWW orientable, modelo por decidir | **Pendiente** | Acentuar pared o elemento de fondo |
| Luz de ambiente 2 | Segunda lámpara LED RGB / RGBWW, opcional | **Pendiente / condicional** | Segundo acento visual si el fondo lo justifica |

**Importante:** el kit PULUZ ya incluye su **propio trípode de iluminación**. El K&F Concept es el **trípode independiente para el móvil**; no hace falta usar uno para sustituir al otro. No se ha confirmado que el reflector incluya un soporte, brazo o pinza de fijación.

---

## 2. Fichas técnicas del equipo adquirido

### 2.1. Softbox PULUZ PU5070EU (Goodio)

| Campo | Valor aportado |
|---|---|
| Marca / modelo | **PULUZ PU5070EU** |
| Dimensiones de la caja de luz | **50 × 70 cm** |
| Lámpara incluida | **LED de 30 W** |
| Casquillo | **E27** |
| Temperatura de color nominal | **5700 K**, blanco tipo luz diurna |
| Índice de reproducción cromática (CRI) | **90** |
| Difusor | **Nailon blanco** |
| Cuerpo del softbox | Tejido reflectante **600D** resistente a altas temperaturas (según ficha aportada) |
| Soporte | Aleación de aluminio; altura regulable de **54 cm a 2 m** |
| Orientación | Ángulo de iluminación ajustable hasta **270°**, según descripción comercial |
| Material del portalámparas | ABS y cerámica |
| Otros accesorios descritos | Bolsa de transporte |
| Características **no confirmadas** | Regulación de brillo (*dimming*), frecuencia de modulación/flicker, iluminancia real en lux, ángulo exacto de emisión y método de control |

**Interpretación práctica:** los **50 × 70 cm** y el difusor permiten obtener una fuente aparentemente grande si se sitúa relativamente cerca del rostro. El LED de **30 W** es la fuente principal; su potencia eléctrica **no equivale** por sí sola a una medición de luz recibida. Los **5700 K** hacen razonable comenzar con un balance de blancos cercano a 5600–5700 K, ajustándolo a la imagen real. El **CRI 90** es un punto de partida favorable para reproducir piel, sin garantizar por sí solo la calidad cromática final.

**Límites:** no asumir que se puede regular la intensidad ni la temperatura de color de la bombilla. Para cambiar la intensidad, usar primero distancia, dirección, cámara y control de luz ambiente. Antes de sustituir la bombilla por otra, comprobar compatibilidad eléctrica, térmica y mecánica con el portalámparas y el softbox.

### 2.2. Reflector PULUZ PU5111 (Goodio)

| Campo | Valor aportado |
|---|---|
| Marca / modelo | **PULUZ PU5111** |
| Tipo | Reflector fotográfico plegable **5 en 1** |
| Forma / tamaño | Circular, **60 cm de diámetro** |
| Superficies | **Blanca, plateada, dorada, negra** y **translúcida/difusora** |
| Estructura | Marco flexible y plegable |
| Contenido indicado | Reflector × 1 |
| Soporte o pinza incluidos | **No confirmados** |

**Uso de cada superficie en este proyecto:**

| Superficie | Efecto | Uso recomendado |
|---|---|---|
| **Blanca** | Rebota luz suave, relativamente neutra | **Predeterminada** para rellenar el lado sombreado del rostro |
| **Plateada** | Reflejo más intenso y direccional | Si el relleno blanco resulta insuficiente; cuidar puntos de brillo y sombras marcadas |
| **Dorada** | Reflejo cálido | Solo para un efecto creativo concreto; puede alterar el tono natural de la piel frente a la luz principal de 5700 K |
| **Negra** | Reduce rebotes ambientales (*negative fill*) | Dar más volumen a la cara, profundizando la sombra de un lado |
| **Translúcida** | Difunde una fuente situada detrás | Para luz de ventana u otra fuente compatible; **no funciona como relleno reflectante** equivalente a la cara blanca |

**Alcance:** un diámetro de **60 cm** es adecuado para un relleno facial o de medio cuerpo cercano, pero no debe considerarse una segunda luz activa. Su eficacia depende del ángulo, la distancia y cuánta luz del softbox alcance su superficie.

### 2.3. Micrófono inalámbrico DJI — kit 1 TX + 1 RX estándar

**Denominación registrada de compra:** «DJI Mic Mini 2», un transmisor (TX) y un receptor **RX estándar**. Se conserva la denominación comunicada por el usuario. Si se necesitan manuales, accesorios o firmware específicos, **comprobar el nombre comercial exacto de la caja y la referencia del producto**, evitando confundir líneas DJI con nombres parecidos.

| Característica | Valor aportado |
|---|---|
| Tipo / patrón polar | Micrófono inalámbrico de solapa, **omnidireccional** |
| Calidad de audio declarada | **48 kHz / 24 bits** |
| Radio | Transmisión digital **2,4 GHz** |
| Alcance máximo anunciado | **Hasta 400 m en condiciones ideales**; no es un objetivo práctico para interiores |
| Reducción de ruido | Activa, **2 niveles** |
| Protección de picos | Limitador automático |
| Modos de voz indicados | Regular, Sonoro y Brillante |
| Transmisores simultáneos admitidos | Hasta **2**, aunque el kit comprado **incluye solo 1 TX** |
| Grabación interna en transmisor | **No**; depende de que el receptor entregue el audio al dispositivo grabador |
| DJI OsmoAudio | Sí, con dispositivos compatibles |
| Respuesta en frecuencia | **20 Hz–20 kHz** |
| Con filtro de graves activado | **100 Hz–20 kHz** |
| Presión sonora máxima | **120 dB SPL** |
| Ruido equivalente | **24 dBA** |
| Bluetooth | **5.3** |
| Batería TX / RX | **114 mAh / 170 mAh** |
| Autonomía TX / RX | Hasta **11,5 h / 10,5 h** |
| Carga TX / RX | Aproximadamente **70 min / 100 min** |
| Dimensiones TX | **28,58 × 28,04 × 13,52 mm** |
| Peso TX | Aproximadamente **11 g** |
| Dimensiones RX | **46,50 × 29,61 × 19,32 mm** |
| Peso RX | **17,8 g** |

**RX estándar:** la variante comprada se describe como receptor convencional para conexión a cámara o móvil **mediante el accesorio o adaptador adecuado**, y **no** como receptor móvil compacto de otra versión. No se ha especificado qué adaptador exacto se incluye ni se ha comprobado su funcionamiento con cada uno de los dos teléfonos.

**Consecuencias de producción:**

- Hacer siempre una prueba grabando vídeo y comprobar que el sonido **proviene realmente del DJI** y no del micrófono integrado del teléfono.
- Al no disponer de grabación interna, si se pierde la conexión, **no habrá respaldo local en el TX** según las características aportadas.
- Situar el transmisor sobre la ropa cerca del pecho, sin rozamiento con tela, cabello ni accesorios; probar posición y niveles antes de cada sesión.
- Comparar reducción de ruido apagada y en los dos niveles disponibles: un procesado excesivo puede deteriorar la naturalidad de la voz en una habitación tranquila.
- Un alcance de 400 m anunciado no garantiza rendimiento con paredes, interferencias Wi-Fi ni obstáculos.

### 2.4. Trípode K&F Concept S254A3 + BV01 — KF09.154

| Característica | Valor aportado |
|---|---|
| Marca / modelo | **K&F Concept S254A3 + BV01** |
| Referencia | **KF09.154** |
| Uso | Fotografía y vídeo; cámara y teléfono con soporte apropiado |
| Altura mínima / máxima | **48 cm / 172 cm** |
| Longitud plegado | **48 cm** |
| Peso del conjunto | **1,36 kg** (referencia prioritaria para KF09.154) |
| Carga máxima declarada | **4 kg** |
| Estructura principal | Aleación de aluminio |
| Tubos / patas | Tubos **pentagonales**, 3 patas con apoyos antideslizantes |
| Columna | Central, telescópica y ajustable |
| Gancho para contrapeso | Sí |
| Cabezal | **BV01**, panorámico e inclinable |
| Giro horizontal | **360°** |
| Inclinación | **−70° a +100°** |
| Orientación | Horizontal y vertical |
| Placa | Liberación rápida, tornillo **1/4"** |
| Bloqueos | Manuales |
| Color | Negro |
| Accesorios indicados | Soporte para smartphone/tableta, mando Bluetooth, placa rápida, bolsa y documentación |

**Precauciones sobre la ficha:** otros distribuidores citan aproximadamente 1,2 kg y 173 cm; para esta referencia usar de forma preferente **1,36 kg, 172 cm y 48 cm plegado** conforme al detalle proporcionado. La construcción principal es de aluminio, pero **no está confirmado** el material exacto de cierres, bisagras, mecanismos internos ni cabezal. Tampoco está documentada una amortiguación fluida profesional del BV01.

**Datos sin confirmar:** espesor de tubos, base con patas abiertas, altura máxima sin alzar columna central, resistencia a vibraciones a máxima altura, amortiguación exacta y disponibilidad de repuestos. La compatibilidad con aros de luz depende de rosca/adaptador y estabilidad real; una carga máxima nominal de 4 kg **no garantiza** que sea estable con cualquier aro grande o peso desplazado.

**Uso en la serie:** establecer encuadre vertical fijo, aprovechar el soporte de smartphone y el mando Bluetooth si son compatibles. Mantener la columna central lo más baja que permita el plano; las patas extendidas ofrecen mayor estabilidad que una columna central elevada al máximo.

### 2.5. Teléfonos disponibles: Galaxy S24+ y POCO F5 (histórico: hoy solo está el POCO F5, ver el aviso del principio)

| Característica | **Samsung Galaxy S24+** | **Xiaomi POCO F5** |
|---|---|---|
| Cámaras traseras | 3 | 3 |
| Principal | **50 MP, f/1.8**, OIS y EIS | **64 MP, f/1.79**, OIS y EIS |
| Sensor principal declarado | Aproximadamente **1/1,56"** | **1/2,0"** |
| Píxel principal / agrupado | **1,0 µm / ~2,0 µm** | **0,7 µm / 1,4 µm** (4 en 1) |
| Ultra gran angular | **12 MP, f/2.2**, ~120° | **8 MP, f/2.2**, 119° |
| Teleobjetivo | **10 MP, f/2.4, óptico 3×** | No dedicado |
| Zoom digital máximo indicado | **30×** | No especificado oficialmente |
| Macro dedicado | No | **2 MP, f/2.4**, enfoque próximo ~4 cm |
| Vídeo cámara trasera 8K | **30 fps** | No |
| Vídeo cámara trasera 4K | **30 / 60 fps** | **30 fps** |
| Vídeo cámara trasera 1080p | **30 / 60 fps** | **30 / 60 fps** |
| Vídeo cámara trasera 720p | Sí | **30 fps** |
| Cámara lenta 1080p | Hasta **240 fps** | Disponible; velocidad no especificada en el dato aportado |
| Cámara lenta UHD | Hasta **120 fps** | No especificada |
| Time-lapse | Sí | Sí |
| HDR de vídeo | **HDR10+** | HDR según modo |
| Autoenfoque principal | Sí | Sí |

**Distribución recomendada:**

- **Samsung Galaxy S24+ = cámara principal (A).** Priorizar su lente trasera principal **1×** para el rostro: sobre el papel tiene sensor de mayor tamaño y más margen de grabación (incluido 4K/60). No implica que todos los modos automáticos produzcan siempre mejor color.
- **Xiaomi POCO F5 = cámara secundaria (B).** Usarlo para un plano lateral, una segunda perspectiva, tomas del escritorio o planos de apoyo; su 4K/30 es suficiente para el destino vertical del proyecto.
- **No elegir por megapíxeles:** el número de MP por sí solo no determina la calidad del vídeo. Priorizar exposición, luz, enfoque, lente principal y consistencia entre tomas.
- **No hay datos de las cámaras frontales ni pruebas de compatibilidad del RX DJI por USB-C** en este inventario; no asumir funciones no aportadas.
- Si se graban **dos cámaras simultáneamente** con un solo kit DJI de **1 TX + 1 RX**, el audio principal se registrará en el dispositivo que reciba la señal. Sincronizar el vídeo de la otra cámara en edición con una palmada de referencia o un método equivalente. No asumir distribución inalámbrica simultánea a ambos móviles.

---

## 3. Concepto visual y estrategia de iluminación

La estrategia sigue siendo obtener **buena luz sobre el rostro, volumen mediante sombras controladas y profundidad del fondo**, sin comprar otro softbox ni un kit de tres paneles. La presentación del creador será breve, combinada con capturas limpias de la web y voz en off.

### 3.1. Montaje principal — vista superior orientativa

```text
                        PARED / FONDO
  ┌────────────────────────────────────────────────┐
  │        [Zona decorada]                         │
  │         ↑ RGB 1 (futura; luz de acento)         │
  │                                                │
  │                  [CREADOR]                     │
  │                 ↙         ↘                    │
  │   SOFTBOX PULUZ                REFLECTOR        │
  │     50 × 70 cm                 PULUZ Ø 60 cm     │
  │         ↘                         ↗            │
  │                                                │
  │         [GALAXY S24+ EN TRÍPODE K&F]           │
  │            POCO F5: toma B opcional            │
  └────────────────────────────────────────────────┘
                         FRENTE
```

**Esquema funcional, no a escala.** Se puede invertir izquierda/derecha según ventana y mobiliario. El soporte propio del softbox es independiente del K&F.

### 3.2. Posiciones iniciales para calibrar en la habitación

| Elemento | Punto de partida | Ajuste |
|---|---|---|
| **Softbox PULUZ 50 × 70 cm** | **30–45°** a izquierda o derecha del eje cámara-rostro; borde superior algo más alto que los ojos, inclinación suave hacia el rostro. Probar a **60–100 cm de la cara**, con seguridad. | Acercar para ganar suavidad e intensidad aparentes; alejar si el rostro queda muy iluminado. Con 30 W fijos, jugar principalmente con distancia/orientación. |
| **Reflector Ø 60 cm, cara blanca** | En el lado opuesto, fuera del encuadre; iniciar a **40–80 cm** del rostro, ajustando el ángulo para que reciba luz del softbox. | Girar o acercar para rellenar. Si no basta, probar cara plateada; si todo se ve plano, separarlo o usar la cara negra para quitar rebote. |
| **Creador** | Si la habitación lo permite, a **80–150 cm o más** de la pared de fondo. | Cuanto mayor separación, menos sombra proyectada y mayor independencia para iluminar fondo. |
| **Galaxy S24+ en K&F** | Cámara trasera principal aproximadamente a altura de los ojos, encuadre vertical, plano medio o medio-corto. | Evitar ultra gran angular muy próximo por distorsión facial; marcar patas del trípode en el suelo. |
| **POCO F5** | Lateral o diagonal para plano B, o reservado para B-roll. | Requerirá **soporte estable adicional** si se pretende usar simultáneamente y no se dispone de uno. No dar por comprado ese soporte. |
| **RGB 1 futura** | Detrás de un objeto, en un rincón o dirigida hacia la pared del fondo, fuera de plano. | Crear zona iluminada localizada; evitar iluminar piel con color. |

Las distancias son **rangos experimentales, no medidas obligatorias**: dependen del espacio, de la iluminancia efectiva de la bombilla y de su dispersión.

### 3.3. Modificadores reales: cómo aprovechar las 5 caras

1. **Retrato natural — configuración base:** softbox a 45° + **cara blanca** del reflector en lado contrario.
2. **Retrato con más contraste:** softbox a 45° + reflector más retirado o **cara negra** para restar rebotes (si el entorno permite colocarla eficazmente).
3. **Relleno extra:** probar **cara plateada** cuando la blanca no alcance; revisar que no genere brillos en mejillas o frente.
4. **Estética deliberadamente cálida:** reservar **cara dorada** para escenas creativas; no usarla como predeterminada con la bombilla de 5700 K.
5. **Luz solar directa por ventana:** la **cara translúcida** podría interponerse como difusor *si se puede sujetar con seguridad*. No ponerla cerca de fuentes de calor ni tapar el softbox sin indicación del fabricante.

**Logística pendiente:** si no existe brazo o pinza para el reflector, usar una solución de sujeción segura y estable; no asumir un soporte incluido. Puede sostenerse manualmente en una prueba, pero para episodios repetidos conviene una fijación que no se desplace ni caiga.

### 3.4. Controlar la luz ambiente

- **Escenario preferido:** cerrar cortinas/persianas si la luz solar cambia mucho entre sesiones; encender siempre el mismo equipo y mantener ubicación.
- Apagar lámparas domésticas cálidas o fluorescentes si mezclan tonos con los **5700 K** del softbox y alteran la piel.
- La luz del sujeto debe dominar la exposición; la RGB se reserva principalmente para el fondo.
- El resultado se debe validar **en vídeo grabado**, no solo mirando a simple vista.

---

## 4. Escalado del fondo: una o dos luces RGB pendientes

### 4.1. Fase cero — equipo disponible hoy

**Ya se puede grabar** con el softbox PULUZ (5700 K), reflector PULUZ en blanco, Galaxy S24+ en K&F y DJI para la voz. Fondo ordenado, poca luz ambiente variable y separación física del creador. **No comprar más luces como requisito previo** para el primer vídeo.

### 4.2. Fase uno — una RGB regulable

**Compra prioritaria de iluminación restante.** Situar una sola lámpara detrás o al lado del sujeto para iluminar **pared, estantería o algún objeto**, creando profundidad y diferenciación. Iniciar con potencia baja y acento moderado (por ejemplo azul suave o turquesa) y comprobar que no cambie el tono de la piel. El color final dependerá de la identidad visual del proyecto.

### 4.3. Fase dos — segunda RGB solo si tiene función distinta

Esquema opcional:

```text
                      PARED DE FONDO
      [RGB 1: acento principal]  [RGB 2: acento leve]
                   [CREADOR]
        [SOFTBOX]                  [REFLECTOR]
                    [MÓVIL A]
```

Utilizarla para dar luz a otra zona, resaltar mobiliario o crear un contraste sutil. **No** duplicar dos manchas de color intensas ni iluminar el rostro desde ambos lados con RGB. Si el fondo es pequeño, una luz bien situada puede funcionar mejor que dos.

### 4.4. Criterios concretos antes de comprar

| Prioridad | Criterio |
|---|---|
| Alta | **Regulación de intensidad** suficientemente fina; evitar que una potencia mínima siga siendo demasiado brillante |
| Alta | **Sin bandas ni parpadeo visibles** al grabar con los dos móviles y la red española de **50 Hz** |
| Alta | Permitir **apuntar la luz** a pared/objeto y colocarla fuera del encuadre |
| Alta | Soporte/alimentación seguros y cables discretos |
| Media | Memorizar color e intensidad para repetir episodios |
| Media | RGBWW o blanco dedicado, solo si después se quiere usar también como fuente blanca |
| Compra | Verificar **precio real, envío a España y garantía** de cada oferta antes de recomendar un modelo |

No se ha seleccionado aún una lámpara ni hay una potencia en W o brillo en lúmenes/lux objetivo; eso requerirá conocer distancia al fondo y tamaño de la zona a iluminar.

---

## 5. Parámetros de grabación recomendados para los dos móviles

### 5.1. Ajuste inicial por cámara

| Parámetro | Galaxy S24+ (A) | POCO F5 (B) |
|---|---|---|
| Rol | Principal: rostro/presentación | Plano lateral, B-roll o respaldo |
| Lente | **Principal trasera 1×** | **Principal trasera 1×** |
| Captura recomendada | **4K/30 fps** | **4K/30 fps**, según capacidad aportada |
| Alternativa ligera | **1080p/30 fps** | **1080p/30 fps** |
| 60 fps | Reservar para movimiento/B-roll si hace falta; S24+ admite 4K/60 | 1080p/60 disponible, no 4K/60 según datos aportados |
| Entrega final | **1080 × 1920, vertical 9:16** | Igual |
| Balance de blancos | Si hay ajuste manual, iniciar **cerca de 5700 K** y comprobar piel | Igual; si automático, intentar bloquearlo si la app lo admite |
| Enfoque/exposición | Bloquear o seguir rostro cuando la app lo permita, evitando cambios bruscos | Igual |
| HDR | Probar inicialmente con **HDR de vídeo desactivado** para facilitar coherencia de edición SDR | Lo mismo si la app permite elegir |

**Por qué no grabar de entrada a 8K:** el S24+ lo admite según la ficha aportada, pero aumenta tamaño/coste de procesado sin aportar necesariamente valor a un vídeo corto entregado en 1080 × 1920. **4K/30** deja margen para reencuadrar y acercar en edición; usar menos si el flujo es pesado.

### 5.2. Frecuencia eléctrica de 50 Hz y parpadeo

En España la corriente alterna es de **50 Hz**; una bombilla o RGB puede modular el brillo y producir bandas en vídeo. **No está confirmado** que la bombilla LED de 30 W sea *flicker-free*.

- **Preferir probar 4K/30 fps** por facilidad de compatibilidad entre los dos teléfonos.
- Si hay control manual de obturación, empezar con **1/50 s** o **1/100 s** como pruebas contra bandas; **1/60 s** puede producir movimiento natural a 30 fps, pero no siempre evita el parpadeo con ciertas luces de red.
- Si la aplicación permite **25 fps** (capacidad aún no confirmada), probar **25 fps y 1/50 s** para una relación favorable con la frecuencia de red.
- Grabar 10–15 segundos y revisar bandas en sombras y pared. Si no hay ajuste manual, ensayar modos/frecuencias disponibles y otras intensidades de la RGB.
- No fijar un obturador manual que ocasione sobreexposición o efectos visuales peores que el automatismo.

### 5.3. Color y exposición

- La luz dominante es **5700 K nominales**; intentar un blanco coherente cercano a este valor y ajustarlo **mirando un fotograma real**, ya que paredes, móvil y difusor modifican la apariencia.
- Evitar que la luz RGB alcance el rostro; no corregir dominantes fuertes del fondo alterando por completo el balance de blancos de la cara.
- Exponer para conservar detalle en la frente, mejillas y camiseta clara; mantener ISO lo más bajo viable.
- La percepción de volumen depende de un **lado de sombra suave**, no de iluminar ambos lados de la cara exactamente igual.
- Desactivar filtros de belleza o modos que alteren el aspecto entre episodios cuando sea posible.

---

## 6. Captación de audio y grabación con una o dos cámaras

### 6.1. Flujo básico (una cámara)

1. Cargar TX y RX del DJI; confirmar conexión entre ambos.
2. Conectar el **RX estándar** al Galaxy S24+ con el adaptador/cable compatible que corresponda al kit real. **No asumir que todos los accesorios están incluidos** hasta revisar la caja.
3. Sujetar TX cerca del pecho, orientado para captar voz sin roce de ropa.
4. Grabar una prueba corta con voz normal, una voz algo más alta y silencios.
5. Escuchar el archivo grabado con auriculares: confirmar que el audio es externo, inteligible y sin saturación, cortes ni procesado excesivo.
6. Grabar el clip final y revisar de nuevo los primeros segundos.

Los modos de voz, el filtro de graves y los **dos niveles** de reducción de ruido mencionados en la ficha se prueban **uno a uno** para elegir una configuración repetible; no se da por hecho que estén disponibles en todos los modos de conexión.

### 6.2. Flujo opcional a dos cámaras

- **A / Galaxy S24+:** encuadre frontal, audio DJI a través del RX.
- **B / POCO F5:** plano lateral o detalle, con su propio audio de referencia.
- Hacer una palmada visible/audible en ambos clips al comenzar; usarla para **sincronizar en edición**.
- Mantener como audio final, preferentemente, el de A/DJI; silenciar el sonido B después de sincronizar.
- Si el POCO se usa simultáneamente, necesita **otro soporte estable** que no consta en el inventario. También debe verificarse dónde se conecta físicamente el receptor según el modo de grabación.

### 6.3. Grabaciones de pantalla

Para mostrar la web, capturar directamente desde el navegador/OBS Studio u otra herramienta equivalente; evitar filmar el monitor con el móvil salvo que el recurso narrativo lo pida. Combinar captura legible con voz o segmentos a cámara; en edición priorizar la herramienta mostrada.

---

## 7. Montaje repetible — procedimiento de cada sesión

1. **Preparar el fondo:** limpiar distracciones y decidir si habrá luz natural; buscar reproducibilidad.
2. **Marcar la posición del creador y de los trípodes:** uno para la cámara K&F y otro integrado en el kit del softbox.
3. **Preparar el Galaxy S24+:** lente principal trasera, soporte firme, vertical 9:16 y cámara a altura de los ojos.
4. **Colocar softbox PULUZ:** 30–45° lateral, algo por encima de los ojos, iniciar a 60–100 cm y evitar exceso de brillo o sombras de cejas.
5. **Preparar reflector PULUZ Ø 60:** cara blanca al otro lado, modificar distancia/giro; fijarlo de forma segura si no se sostiene manualmente.
6. **Comprobar fondo:** separar al sujeto de pared; cuando exista RGB, iluminar un área del fondo y mantener la luz lejos de la cara.
7. **Ajustar cámara:** empezar con 4K/30, revisar blancos cercanos a 5700 K, exposición y enfoque; buscar bandas por LED.
8. **Conectar DJI 1 TX + 1 RX:** colocación de TX, ruta del RX, prueba real de audio grabado, ausencia de roces.
9. **Si se usa POCO F5:** fijarlo de manera segura como cámara B y grabar referencia de sincronización.
10. **Hacer una toma de 10–15 s:** revisar color de piel, ojos, sombras, fondos, estabilidad, parpadeos y audio antes del rodaje completo.
11. **Registrar configuración:** foto del set desde fuera de cámara y breve anotación de posiciones, cara del reflector, ajustes cámara, audio y, cuando existan, valores RGB.

**Plantilla mínima de continuidad para cada episodio:**

```text
Fecha / episodio:
Habitación y luz natural (sí/no):
Creador (posición):
Softbox (lado / ángulo / distancia / altura):
Reflector (cara / lado / distancia / soporte):
Galaxy S24+ (altura / distancia / lente / resolución / fps):
POCO F5 (se utilizó / posición / resolución / fps):
Balance de blancos / exposición / obturación (si procede):
DJI (conexión / modo voz / reducción ruido / prueba OK):
RGB 1 (si existe: posición / color / intensidad):
RGB 2 (si existe: posición / color / intensidad):
Observaciones (bandas, sombras, audio, etc.):
```

---

## 8. Resolución de problemas

| Problema | Causa probable | Corrección inicial |
|---|---|---|
| Cara con sombras demasiado fuertes | Softbox muy lateral/alta; reflector blanco mal orientado | Acercar/reorientar reflector o probar cara plateada de forma moderada |
| Cara sin volumen | Demasiada luz frontal, reflector demasiado cerca o rebotes de sala | Mantener softbox a 30–45°, retirar reflector o usar cara negra |
| Piel amarilla/azulada | Mezcla de bombilla **5700 K** con lámparas cálidas; balance automático cambiante | Eliminar mezcla de luces, fijar blancos aproximados y comprobar en vídeo |
| Fondo plano | Creador pegado a pared, falta de acento visual | Separar sujeto; después añadir primera RGB hacia el fondo |
| Fondo de color demasiado intenso | RGB brillante o apuntada hacia el sujeto | Reducir intensidad y orientar sobre pared/objeto |
| Bandas de luz / *flicker* | Modulación LED y obturación | Probar 1/50 o 1/100 si hay ajuste; cambiar modo/fps o intensidad y verificar con grabación |
| Rostro sobreexpuesto | Softbox de 30 W demasiado cerca o exposición automática | Alejar o girar softbox; controlar exposición/ISO |
| Reflejo duro en gafas o pantallas | Ángulo directo del softbox | Cambiar altura y desplazamiento lateral de luz/cámara |
| Audio suena distante | Vídeo usando micrófono interno del móvil | Confirmar receptor físico, conexión reconocida y audio de prueba |
| Voz con artefactos | Reducción de ruido demasiado intensa o roces | Bajar/desactivar reducción, recolocar TX y revisar ganancia |
| Audio interrumpido | Interferencias, batería, adaptador o mala conexión | Revisar carga, conexión, distancia, accesorios y entorno inalámbrico |
| Plano B no sincronizado | Dos cámaras grabadas por separado | Sincronizar por palmada o audio común en edición |
| Cámara vibra al tocar el móvil | Columna del K&F muy elevada o suelo inestable | Bajar columna central, abrir patas firmemente y usar mando Bluetooth si funciona |
| Reflector se cae o cambia de posición | No se ha confirmado soporte dedicado | Usar fijación estable y fuera del paso; no improvisar soportes peligrosos |

---

## 9. Plan de inversión restante y límites conocidos

**No es necesario comprar:** otro softbox para empezar, otro trípode para el Galaxy S24+ o un aro de luz como condición de calidad. Ya hay luz principal de 50 × 70 cm, un reflector versátil, trípode de cámara y micrófono externo.

**Siguiente compra prevista:** **una lámpara RGB regulable para el fondo**. Evaluar su resultado antes de adquirir una segunda. Si el fondo queda pequeño o limpio con una sola, mantener ese montaje.

**No confundir accesorio opcional con compra aprobada:** el uso simultáneo de ambos móviles podría requerir **un segundo soporte**, la colocación fija del reflector podría requerir **pinza o brazo**, y la conexión RX-móvil podría requerir **adaptador compatible**. Su existencia **no está confirmada** y no se incluyen como adquisiciones pendientes obligatorias sin revisar el contenido real de los paquetes.

### Datos que faltan para pasar de recomendaciones a planos exactos

- Medidas y distribución de la habitación: dimensiones, ventana, color de pared, mobiliario y posición final del creador.
- Fotografías del set montado para confirmar ángulos, ubicación del reflector, sombras, encuadre y separación de fondo.
- Identificación del adaptador incluido con el receptor DJI y prueba real de conexión con **Galaxy S24+** y/o **POCO F5**.
- Comportamiento de parpadeo y nivel de luz real de la bombilla PULUZ 30 W a la distancia prevista.
- Posibilidad de controles manuales en las aplicaciones de cámara elegidas (25 fps, obturación, ISO, blancos, bloqueo de foco/exposición).
- Cómo se sostendrá el reflector en sesiones sin ayuda y si se grabarán ambas cámaras a la vez.
- Modelo, coste, montaje y nivel de regulación de una o dos RGB futuras.

---

## 10. Instrucciones para futuras conversaciones dentro del proyecto

1. **Partir de este inventario como vigente**, salvo nueva actualización del creador. El softbox no es genérico: es **PULUZ PU5070EU, 50 × 70 cm, E27 LED 30 W, 5700 K, CRI 90**.
2. **El reflector es PULUZ PU5111 de 60 cm, 5 en 1**, no un reflector de dimensiones o color desconocidos. Usar **blanco** como relleno predeterminado; plata/negro/dorado/translúcido según propósito.
3. **El trípode para móvil es K&F Concept S254A3 + BV01 (KF09.154), 48–172 cm, carga nominal de 4 kg**; el kit softbox tiene su propio trípode 54–200 cm.
4. **Hay dos teléfonos disponibles**, Samsung Galaxy S24+ y Xiaomi POCO F5. Recomendar por defecto S24+ como cámara A y POCO F5 como cámara B, sin afirmar que haya segundo soporte comprado.
5. **El audio está cubierto** por el kit DJI declarado como «Mic Mini 2», **1 TX + 1 RX estándar**, con especificaciones aportadas en § 2.3. **No asumir grabación interna** ni conexiones/adaptadores verificados; comprobar modelo comercial exacto al hablar de compatibilidad.
6. **El objetivo principal sigue siendo contenido vertical**: creador en cámara + demostración real de miniherramientas con captura legible, no tutorial técnico largo ni equipo de estudio complejo.
7. **Plan de iluminación:** softbox lateral 30–45° → reflector blanco en lado opuesto → distancia al fondo → una RGB de acento (aún por comprar). La segunda RGB es opcional.
8. **No recomendar comprar otros focos por defecto.** Cualquier nueva compra debe resolver una limitación observada de una grabación real y considerar coste y disponibilidad en España.
9. **Diferenciar especificaciones aportadas de recomendaciones propias:** las tablas técnicas son información comunicada; posiciones/valores de cámara son puntos de partida a comprobar.
10. **Ante futuras recomendaciones de lámparas RGB**, comparar precios finales auténticos, disponibilidad, envío, capacidad de atenuación, control del haz, estabilidad y ausencia de parpadeo con vídeo real.

---

**Estado al cierre de esta versión:** los componentes principales de imagen, iluminación y audio ya están adquiridos; aún no hay constancia de pruebas del set completo ni del modelo final de luz ambiental de fondo. El próximo paso operativo es montar todo y grabar un clip de prueba con el Galaxy S24+ antes de decidir la primera RGB.
