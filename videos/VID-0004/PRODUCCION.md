# VID-0004 · Producción

Rodaje, ingesta, animación y montaje. Referencias: [TECNICA](../../guias/TECNICA.md) · [SET](../../guias/SET.md).

## Control

- Estado: EN_PRODUCCION
- Bloqueo: NINGUNO
- Siguiente_paso: Ale: ver y escuchar la edición v04 (media/trabajo/edicion_v04.mp4) y decir qué cambia. Antes del OK-3: miniapp publicada con las mismas pantallas (C3, C4, C5), link en cada bio (C8) y Plan B accesible desde la portada de miminiapp.com (C10; el 2026-12-15 la portada no la muestra), enlaces de R02 y R04 y Content ID de la música
- Perfil_visual: v2
- Perfil_tecnico: 1080x1920 · 30 fps · H.264 · SDR BT.709 · AAC 48 kHz
- Editor: HyperFrames 0.9.42 (`hyperframes/edicion/`)

## Rodaje

| toma | escena | qué grabar | cámara o pantalla | hecha |
|---|---|---|---|---|
| T0 | — | Prueba de 5 s con los ajustes del set, hablando: Claude revisa el recorte, la exposición y que el audio sea del DJI | Galaxy S24+ (Log) | sí (`20261214_194156.mp4`, 40 s): repetir tras corregir audio y fondo |
| T1 | S01 | Beat 1, confesión: «Muchas veces dejé mis metas en enero, pero este año hice una app.» 2–3 tomas | Galaxy S24+ (Log) | sí |
| T2 | S02 | Beat 2: «Y no es falta de ganas: es que nunca planeé el día en que no las tengo.» 2–3 tomas | Galaxy S24+ (Log) | sí |
| T3 | S03 | Beat 3: «Por eso hice Plan B. Es gratis y funciona así.» 2–3 tomas, con el gesto de manos en «Plan B» | Galaxy S24+ (Log) | sí |
| T4 | S04–S06 | Beat 4, la voz de la demo: entera y también en dos trozos (hasta «estiramientos» y «Y te lo llevas…») | Galaxy S24+ (Log) | sí |
| T5 | S07 | Beat 5: «Este año no las dejo en enero. ¿Y tú? El link está en mi perfil.» 2–3 tomas y un segundo quieto al final | Galaxy S24+ (Log) | sí |
| T6 | S07 | CTA alternativo: «Este año no las dejo en enero. ¿Y tú? Está gratis en miminiapp.com.» 2–3 tomas | POCO F5 | no |
| T7 | S01 | Gancho G2: «Planeaste tus metas. ¿Planeaste el día que no vas a tener ganas?» 2–3 tomas | POCO F5 | no |
| R05 | S04–S06 | La app real desde `staging` con `grabar.mjs`, al ritmo de la voz grabada (lo hace Claude después de la ingesta) | Pantalla | sí (2026-12-15) |
| R06 | S06 | Opcional: pantalla de bloqueo del celular con la imagen de Plan B, sin notificaciones, 3–5 s | Pantalla del celular | no |

Antes y después de cada frase, un segundo quieto mirando a la lente. La interpretación de cada beat está en [VID-0003/GUION_BEATS.md](../VID-0003/GUION_BEATS.md), con los cambios de GUION → Notas de revisión. R02 y R04 son de stock y ya están descargados.

**Comprobaciones antes de grabar:** HDR desactivado; 4K a 30 fps con la lente 1×; obturación 1/50 e ISO 100–400; 5600 K manual con el softbox; tasa de fotogramas automática y estabilización desactivadas; anti bandas a 50 Hz; ubicación desactivada; TX y RX del DJI cargados y conectados, prueba grabada y escuchada (que el sonido sea del DJI); celular en modo avión o sin notificaciones; nada personal en cuadro; guion leído una vez en voz alta con cronómetro (30–33 s; si pasa de 38 s, se recorta la demo).

- Fecha: 2026-12-14 (prevista)
- Set (luz, posición, reflector): [SET → Configuración vigente](../../guias/SET.md#configuración-vigente-2026-11-19): softbox de lado a 45–60° y 50–70 cm de la cara, reflector al lado contrario, luz de contorno detrás, Ale a 1 m o más de la pared, encuadre abierto para recortar
- Cámara (móvil, resolución, fps, HDR, blancos): POCO F5, modo Pro de vídeo, 4K 30 fps, lente W 1×, 1/50, ISO 100–400, 5600 K manual, HDR desactivado, enfoque manual sobre los ojos con pico de enfoque (automático si no hay quien ayude)
- Audio (DJI, modo, prueba escuchada): DJI Mic Mini 2 (1 TX + 1 RX); prueba pendiente
- Observaciones: T0 (2026-12-14, `20261214_194156.mp4`) grabada con el **Galaxy S24+ en Log**, no con el POCO F5. Imagen: HEVC 10 bits, Rec.2020 sin etiqueta de curva (Log), 4K a 30 fps variable (media 29,99), ≈ 96 Mb/s, enfoque nítido, luz lateral con volumen (con `estudio_log_v03` y recorte x = 540: mejilla iluminada ≈ 199/166/148, frente ≈ 198/162/142, sin quemar). **Fondo violeta**: pared ≈ 158/147/231 y 135/101/232, casi tan clara como la cara, y el violeta entra en la mejilla de sombra (≈ 126/93/169). **Audio dudoso**: estéreo con los dos canales distintos (L−R solo 8 dB por debajo de L+R, fase media 0,41), lo que apunta a los micrófonos del celular y no al DJI (con un TX, los dos canales salen iguales); nivel bajo (−29 LUFS integrados, picos −9,6 dBFS), suelo de ruido ≈ −54 dB. El fondo es la luz nueva **Rollei Compact RGB** (tono 240°, 50 %): la cámara la ve ≈ 19° más hacia el magenta (pared ≈ 259°), y la Señal `#2E6BFF` está en ≈ 223°. Siguiente prueba: tono ≈ 205°, potencia 20–30 % y la luz solo sobre la pared, sin tocar techo ni a Ale. **Segunda prueba de luz** (`20261214_195921.mp4`, 38 s; Rollei a 205°, 25 %, softbox movido): la pared sale **cian** (≈ 72/191/200 con el LUT oficial, tono ≈ 184°) y más clara que la cara (luminancia ≈ 166 frente a ≈ 153). La rueda de la Rollei no se desplaza igual en todo el giro: 205° → ≈ 184° y 240° → ≈ 259°; interpolando, la Señal (≈ 223°) queda en **≈ 222° en la luz**. Cara mejor: frente ≈ 202/172/136 y mejilla iluminada ≈ 174/150/120 (frente solo ≈ 23 puntos por encima), sombra neutra ≈ 132/120/100 sin el tinte de fondo. **La cámara bajó o se inclinó**: los tubos del zócalo subieron ≈ 150 px (de y ≈ 3460 a ≈ 3315) y ahora entran en la ventana 1316×2340 desde y = 1070. **Tercera prueba** (`20261214_201302.mp4`, 29 s; Rollei al otro lado, a la izquierda de cuadro, a 222° y 20 %; luz cálida del lado del cuadro, fuera del recorte): la Rollei da una mancha en la pared de tono ≈ 199–207° (≈ 105/171/226 junto a la cabeza con el LUT oficial), azul cielo, aún ≈ 20° por debajo de la Señal; el resto de la pared queda gris azulado (≈ 120/151/177) y por debajo de la cara. Rueda medida: 205° → ≈ 184°, 222° → ≈ 203°, 240° → ≈ 259°; siguiente prueba **≈ 230°**. Cara: frente ≈ 207/177/151, mejilla del softbox ≈ 203/176/157, otra mejilla ≈ 164/142/125: sin quemar y más pareja que en la tercera calibración (menos volumen). Cámara de vuelta: los tubos quedan en y ≈ 3375–3420 y solo fuera de la ventana o tapados por Ale. **Decisión de Ale (2026-12-14): encuadre centrado en él aunque el cuadro quede cortado.** Ventana nueva para VID-0004: **1316×2340 desde x = 290, y = 1070** (cara en el centro; fuera quedan el pie de la Rollei, el softbox, la lámpara cálida, la mesa y los tubos). **Cuarta prueba** (`20261214_202107 (2).mp4`, 29 s; Rollei a 230°, trípode retrocedido según Ale): el fondo (cuadro, techo, lámpara, pie de la Rollei) está **en el mismo píxel que en la tercera**, así que la cámara no cambió de sitio respecto a la pared; Ale sale ≈ 7 % más pequeño (más lejos de la cámara). Con la ventana centrada (**x = 374**, y = 1070) los brazos caben hasta los bordes, sin aire. Rollei: el halo y el resto de la pared dan **≈ 217–218°** (≈ 119/165/246 junto a la cabeza, con el LUT oficial), ya cerca de la Señal (≈ 223°); el centro de la mancha se satura (azul en 255) y por eso vira a cian (≈ 199°). Cara: frente ≈ 200/171/152, mejillas ≈ 188/163/148 y 152/130/120, sin quemar. **Quinta prueba** (`20261214_203156.mp4`, 42 s; Rollei a 235°, 20 %, ≈ 50 cm más lejos de la pared y fuera de cuadro; el trípode no puede retroceder más, así que el encuadre se queda así): la mancha desaparece y la pared entera queda de un azul lavanda uniforme a **≈ 223–230°**, en la Señal. Con `estudio_log_v03` y la ventana centrada (**x = 302**, y = 1070): pared junto a la cabeza ≈ 141/166/231 (luminancia ≈ 165), pared baja a la derecha ≈ 116/124/162 (≈ 125); frente ≈ 194/156/132 (≈ 162), mejilla del softbox ≈ 184/153/142 (≈ 159), otra mejilla ≈ 172/134/111 (≈ 140). **La pared a la izquierda de la cabeza queda tan clara como la cara** (con el LUT oficial, azul en 255) y la mejilla del lado de la Rollei se enfría un poco (tono ≈ 2° frente a ≈ 20° de la otra). Siguiente ajuste: Rollei al **12–15 %** con el mismo tono.

## Ingesta

| archivo | escena | resolución · fps · color | audio | notas |
|---|---|---|---|---|
| `20261214_194156.mp4` | T0 | 2160×3840 (rotación) · 30 VFR · HEVC 10 bits Log Rec.2020 | AAC 48 kHz estéreo, canales distintos (¿micro del celular?) | Prueba de set; no es material del montaje |
| originales/20261214_210901.mp4 | S01–S07 | 2160×3840 · 30 fps (VFR, media 30,00) · HEVC 10 bits Samsung Log, Rec.2020 | DJI Mic Mini 2: canales iguales, ruido de fondo ≈ −80 dB; picos a 0 dBFS con saturación breve (≤ 10 muestras seguidas) | Grabación real, 9 min 39 s, Galaxy S24+ |

Originales intactos en `media/originales/`. Comprobación: `python scripts/marco.py inspeccionar <archivo> --perfil ingesta`.

## Animación

- Herramienta y versión: HyperFrames 0.9.42, GSAP; base de VID-0003 v07
- Escenas animadas y entrega (MP4 por escena, WAV, SRT):
- Prueba de seek (inicio, medio, final):

## Montaje

- Proyecto_editor: `hyperframes/edicion/` ([README](hyperframes/edicion/README.md))
- Corte_actual: `media/trabajo/corte_v03.mp4` (29,30 s, 879 fotogramas), desde el original en Log con `media/trabajo/cortar_v03.py`: el v02 sin la ralentización antes de «¿Y tú?». Voz: la mejorada de Ale (`voz_corte_v02-mejorada-v2.wav`), sin los 0,167 s de más del v02, en `voz.wav`
- Cambios frente al guion: La voz es literal. El celular de la demo dice «20:00» y la app «Agregar recordatorio» (texto nuevo de `staging`). El CTA muestra «Link en mi perfil» con el botón «miminiapp.com» (C8 y C10, Ale) y «Plan B · gratis y sin cuenta» (C5). R06 no se usa. R02 va como tarjeta junto a la cara, no a pantalla completa
- Color aplicado: `estudio_log_v03.cube`, un solo LUT. Ventana 1440×2560 desde x = 256, y = 666 (el zoom de 1,5× que eligió Ale; sustituye a la de 1316×2340)
- Mezcla (voz, música, efectos): Voz a −17,4 LUFS, música 6 dB por debajo (baja ≈ 3 dB al hablar) y hundida en la demo (−9 dB y sin agudos, de 11,0 a 23,4 s), 39 efectos del banco; másteres a −14,2 y −14,2 LUFS, pico −1,4 y −1,3 dBFS
- Subtítulos: Frases palabra a palabra en pantalla, dentro de la composición

## Correcciones

| ronda | tiempo | defecto | cambio | verificado |
|---|---|---|---|---|

## Tiempo

| fecha | tarea | minutos |
|---|---|---|

## Historial

- 2026-12-14 · OK-2 · v01 · e21ea1a8b67a · Ale en chat, 2026-12-14: «OK-1 y OK-2» (respuesta a «¿Das el visto bueno a la semana W53 y al guion v01 para grabar hoy?»)
- 2026-12-14 · Estado → EN_PRODUCCION
- 2026-12-15 · Corte v01 · Voz conforme al guion v01, con el CTA de T5 («El link está en mi perfil»). Pausas de más de 0,8 s: 7,8 s (0,96), 11,8 s (1,37), 21,8 s (0,89) y 25,7 s (1,18). Antes de «¿Y tú?» hay solo 0,20 s
- 2026-12-15 · Corte v02 (29,47 s) · Ale pide solo los cortes y más tiempo al final para información en pantalla. Pausas entre frases en 0,46–0,55 s y 0,69 s antes de «Y te lo llevas»; quitado un ruido de boca tras «tu plan B»; pausa antes de «¿Y tú?» de 0,20 a 0,37 s (cinco fotogramas a media velocidad); 2,15 s de toma real quieta tras la última palabra. Entradas de escena: S02 3,83 · S03 7,97 · S04 11,43 · S05 15,57 · S06 19,83 · S07 23,33
- 2026-12-15 · Corte v03 y edición v01 · Ale: «No me gustó la ralentización que hiciste al final. Dejalo como estaba original. Vamos a dejar el video así y arrancamos a editar con el mismo estilo de edición de VID-0003». `media/trabajo/edicion_v01.mp4` y `edicion_v01_sin_musica.mp4` (29,30 s, 1080×1920, 30 fps). Estilo de VID-0003 v07 adaptado al encuadre nuevo (ver el README de la edición); demo grabada de nuevo en `staging` con fecha 2027-01-12. Picos: «app» 3,45 s · el plan 19,58 s · «¿Y tú?» 25,18 s, tras 0,63 s sin música. Revisado en capturas de 56 momentos y hojas a 2 y 3 fps. **Mezcla medida, no escuchada por Claude**
- 2026-12-15 · Edición v02 · Ale: «no hiciste trabajo de volumen. Cuando sale la demo, me gustaría que la musica baje de volumen para que parezca una inmersión». Misma imagen que la v01. La música se hunde mientras crece el celular (11,0–11,7 s: −9 dB y filtro de agudos a 1,8 kHz), sube un poco cuando aparece el plan y vuelve completa al regresar a cámara (23,0–23,4 s). `media/trabajo/edicion_v02.mp4` y `edicion_v02_sin_musica.mp4`. Medida, no escuchada por Claude
- 2026-12-15 · Edición v03 · Ale: «El broll de los zapatos, también quisiera que entrara en una transición a pantalla como entra la chica del movil». R02 (4,28–5,93 s) pasa de pantalla completa a tarjeta junto a la cara, con la misma entrada, salida y sonido que R04; los textos de la frase van al pecho. Lo demás, igual que la v02. `media/trabajo/edicion_v03.mp4` y `edicion_v03_sin_musica.mp4`. Medida, no escuchada por Claude
- 2026-12-15 · Edición v04 · Ale: «Al final del video el recuadro del link quiero que apunte a "miminiapp.com"». El botón de la tarjeta final pasa de «cerobytes» a «miminiapp.com»; «MINIAPP 01» va encima del teléfono en el cierre, porque debajo tocaba la cara. Voz y resto, igual que la v03. `media/trabajo/edicion_v04.mp4` y `edicion_v04_sin_musica.mp4`. Medida, no escuchada por Claude
