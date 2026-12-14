# VID-0004 · Producción

Rodaje, ingesta, animación y montaje. Referencias: [TECNICA](../../guias/TECNICA.md) · [SET](../../guias/SET.md).

## Control

- Estado: EN_PRODUCCION
- Bloqueo: NINGUNO
- Siguiente_paso: Ale: mandar la prueba de 5 s (T0) para revisar recorte, luz y audio del DJI; después grabar T1–T7 y dejar los archivos en videos/VID-0004/media/originales/
- Perfil_visual: v2
- Perfil_tecnico: 1080x1920 · 30 fps · H.264 · SDR BT.709 · AAC 48 kHz
- Editor: PENDIENTE

## Rodaje

| toma | escena | qué grabar | cámara o pantalla | hecha |
|---|---|---|---|---|
| T0 | — | Prueba de 5 s con los ajustes del set, hablando: Claude revisa el recorte, la exposición y que el audio sea del DJI | POCO F5 | no |
| T1 | S01 | Beat 1, confesión: «Muchas veces dejé mis metas en enero, pero este año hice una app.» 2–3 tomas | POCO F5 | no |
| T2 | S02 | Beat 2: «Y no es falta de ganas: es que nunca planeé el día en que no las tengo.» 2–3 tomas | POCO F5 | no |
| T3 | S03 | Beat 3: «Por eso hice Plan B. Es gratis y funciona así.» 2–3 tomas, con el gesto de manos en «Plan B» | POCO F5 | no |
| T4 | S04–S06 | Beat 4, la voz de la demo: entera y también en dos trozos (hasta «estiramientos» y «Y te lo llevas…») | POCO F5 | no |
| T5 | S07 | Beat 5: «Este año no las dejo en enero. ¿Y tú? El link está en mi perfil.» 2–3 tomas y un segundo quieto al final | POCO F5 | no |
| T6 | S07 | CTA alternativo: «Este año no las dejo en enero. ¿Y tú? Está gratis en miminiapp.com.» 2–3 tomas | POCO F5 | no |
| T7 | S01 | Gancho G2: «Planeaste tus metas. ¿Planeaste el día que no vas a tener ganas?» 2–3 tomas | POCO F5 | no |
| R05 | S04–S06 | La app real desde `staging` con `grabar.mjs`, al ritmo de la voz grabada (lo hace Claude después de la ingesta) | Pantalla | no |
| R06 | S06 | Opcional: pantalla de bloqueo del celular con la imagen de Plan B, sin notificaciones, 3–5 s | Pantalla del celular | no |

Antes y después de cada frase, un segundo quieto mirando a la lente. La interpretación de cada beat está en [VID-0003/GUION_BEATS.md](../VID-0003/GUION_BEATS.md), con los cambios de GUION → Notas de revisión. R02 y R04 son de stock y ya están descargados.

**Comprobaciones antes de grabar:** HDR desactivado; 4K a 30 fps con la lente 1×; obturación 1/50 e ISO 100–400; 5600 K manual con el softbox; tasa de fotogramas automática y estabilización desactivadas; anti bandas a 50 Hz; ubicación desactivada; TX y RX del DJI cargados y conectados, prueba grabada y escuchada (que el sonido sea del DJI); celular en modo avión o sin notificaciones; nada personal en cuadro; guion leído una vez en voz alta con cronómetro (30–33 s; si pasa de 38 s, se recorta la demo).

- Fecha: 2026-12-14 (prevista)
- Set (luz, posición, reflector): [SET → Configuración vigente](../../guias/SET.md#configuración-vigente-2026-11-19): softbox de lado a 45–60° y 50–70 cm de la cara, reflector al lado contrario, luz de contorno detrás, Ale a 1 m o más de la pared, encuadre abierto para recortar
- Cámara (móvil, resolución, fps, HDR, blancos): POCO F5, modo Pro de vídeo, 4K 30 fps, lente W 1×, 1/50, ISO 100–400, 5600 K manual, HDR desactivado, enfoque manual sobre los ojos con pico de enfoque (automático si no hay quien ayude)
- Audio (DJI, modo, prueba escuchada): DJI Mic Mini 2 (1 TX + 1 RX); prueba pendiente
- Observaciones:

## Ingesta

| archivo | escena | resolución · fps · color | audio | notas |
|---|---|---|---|---|

Originales intactos en `media/originales/`. Comprobación: `python scripts/marco.py inspeccionar <archivo> --perfil ingesta`.

## Animación

- Herramienta y versión:
- Escenas animadas y entrega (MP4 por escena, WAV, SRT):
- Prueba de seek (inicio, medio, final):

## Montaje

- Proyecto_editor:
- Corte_actual:
- Cambios frente al guion:
- Color aplicado:
- Mezcla (voz, música, efectos):
- Subtítulos:

## Correcciones

| ronda | tiempo | defecto | cambio | verificado |
|---|---|---|---|---|

## Tiempo

| fecha | tarea | minutos |
|---|---|---|

## Historial

- 2026-12-14 · OK-2 · v01 · e21ea1a8b67a · Ale en chat, 2026-12-14: «OK-1 y OK-2» (respuesta a «¿Das el visto bueno a la semana W53 y al guion v01 para grabar hoy?»)
- 2026-12-14 · Estado → EN_PRODUCCION
