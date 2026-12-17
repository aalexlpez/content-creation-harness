# VID-0004 · Evidencia de resultados

Fotos del vídeo para dejar constancia de cómo quedaron la luz, el encuadre y la edición, y poder repetir el set. Están en [evidencia/](evidencia/): JPEG de 1080×1920 (unos 100 KB cada uno), sacados de los archivos con ffmpeg, sin retoques. A diferencia de los medios, sí van a Git.

- Fecha de grabación: 2026-12-14 (toma `media/originales/20261214_210901.mp4`)
- Fotos sacadas el: 2026-12-17
- Edición de referencia: v04 (`media/trabajo/edicion_v04.mp4`)

## Encuadre y color

Todas del mismo instante (original 72,30 s; corte 2,20 s, «Muchas veces dejé mis metas en enero»).

| foto | qué muestra |
|---|---|
| [01_original_log_sin_encuadre.jpg](evidencia/01_original_log_sin_encuadre.jpg) | La toma completa (2160×3840) tal como sale del celular, en Log: gris y lavada, como debe verse |
| [02_lut_sin_encuadre.jpg](evidencia/02_lut_sin_encuadre.jpg) | La toma completa con `estudio_log_v03.cube`, sin recortar: se ven el softbox (arriba a la izquierda), la lámpara del techo, el radiador, la mesa y el zócalo |
| [03_ventana_de_encuadre.jpg](evidencia/03_ventana_de_encuadre.jpg) | Qué parte se usa: ventana de 1440×2560 desde x = 256, y = 666 (el zoom de 1,5× que eligió Ale); lo oscurecido se descarta |
| [04_encuadre_final.jpg](evidencia/04_encuadre_final.jpg) | El encuadre final a 1080×1920, sin gráficos (el fondo de la edición) |
| [05_comparacion.jpg](evidencia/05_comparacion.jpg) | Las cuatro anteriores lado a lado |

## Configuración del set

| qué | valor | fuente |
|---|---|---|
| Cámara | Galaxy S24+, modo Pro de vídeo en Log, 4K a 30 fps, lente 1× | Medido en el archivo: HEVC 10 bits, Rec.2020, 30 fps variables (media 30,00) |
| Ajustes de cámara | 1/50, ISO 100–400, 5600 K manual, HDR y estabilización desactivados | Lista de comprobación de [PRODUCCION](PRODUCCION.md#rodaje); no quedan en el archivo |
| Luz principal | Softbox de lado, a la izquierda de cuadro, dentro de la toma completa y fuera del recorte | Foto 02 y quinta prueba de luz |
| Luz de fondo | Rollei Compact RGB a 235° y 20 %, a la izquierda de cuadro, unos 50 cm más lejos de la pared que en las pruebas y fuera de cuadro | Ale en chat y quinta prueba ([PRODUCCION → Rodaje](PRODUCCION.md#rodaje)). **Por confirmar** si se bajó al 12–15 % que se propuso; la pared medida coincide con la quinta prueba (al 20 %) |
| Luz de relleno | Lámpara cálida al lado del cuadro, fuera del recorte | Ale en chat |
| Sonido | DJI Mic Mini 2 en la camiseta; voz mejorada por Ale después (`voz_corte_v02-mejorada-v2.wav`) | Medido: canales iguales, ruido ≈ −80 dB |
| Color | `marca/color/estudio_log_v03.cube`, un solo LUT y ningún otro ajuste | `cortar_v03.py` |

**Valores medidos** en el encuadre final (foto 04; RGB 0–255, media de 13×13 píxeles):

| punto | RGB | luminancia | tono |
|---|---|---|---|
| Frente | 193/154/128 | 160 | 24° |
| Mejilla izquierda de cuadro | 169/134/125 | 141 | 12° |
| Mejilla derecha de cuadro | 172/135/117 | 142 | 20° |
| Pared junto a la cabeza (izq.) | 141/164/230 | 164 | 224° |
| Pared arriba | 132/143/205 | 145 | 231° |
| Pared baja derecha | 127/135/171 | 136 | 229° |
| Camiseta | 55/67/89 | 66 | 219° |

Lectura: la pared queda en el azul de la Señal (≈ 223°) y nada se quema. Lo que se puede mejorar: **la pared junto a la cabeza es tan clara como la frente**, así que la cara no se despega del fondo por brillo, solo por color; y las dos mejillas están casi iguales (luz con poco volumen). Para la próxima: Rollei al 12–15 % o más lejos, y el softbox algo más de lado.

## Resultado

Fotogramas de la edición v04 en los momentos clave.

| foto | segundo | qué muestra |
|---|---|---|
| [06_resultado_promesa.jpg](evidencia/06_resultado_promesa.jpg) | 0,6 | Promesa arriba y «MUCHAS VECES» |
| [07_resultado_enero_detras.jpg](evidencia/07_resultado_enero_detras.jpg) | 1,7 | «ENERO» detrás de la cabeza, con la pared oscurecida |
| [08_resultado_pico1_app.jpg](evidencia/08_resultado_pico1_app.jpg) | 3,6 | Pico 1: «hice una APP» y el teléfono flotante |
| [09_resultado_recurso_zapatos.jpg](evidencia/09_resultado_recurso_zapatos.jpg) | 4,8 | Recurso R02 como tarjeta junto a la cara |
| [10_resultado_plan_b_entre_las_manos.jpg](evidencia/10_resultado_plan_b_entre_las_manos.jpg) | 9,2 | «Plan B» entre las manos, etiqueta y flecha |
| [11_resultado_demo.jpg](evidencia/11_resultado_demo.jpg) | 13,3 | Demo de la app real sobre la cara desenfocada |
| [12_resultado_pico2_el_plan.jpg](evidencia/12_resultado_pico2_el_plan.jpg) | 19,8 | Pico 2: el plan escrito a todo el ancho |
| [13_resultado_barra_enero.jpg](evidencia/13_resultado_barra_enero.jpg) | 24,6 | La barra «/» corta «ENERO» |
| [14_resultado_pico3_y_tu.jpg](evidencia/14_resultado_pico3_y_tu.jpg) | 25,4 | Pico 3: «¿Y TÚ?» con eco |
| [15_resultado_cierre_cta.jpg](evidencia/15_resultado_cierre_cta.jpg) | 28,6 | Cierre: «Este año, sí.» y la tarjeta con «miminiapp.com» |
| [16_hoja_1fps.jpg](evidencia/16_hoja_1fps.jpg) | 0–29 | Hoja de contacto: un fotograma por segundo |

Si cambia la edición, se repiten las fotos de resultado con la versión nueva y se actualiza esta página.
