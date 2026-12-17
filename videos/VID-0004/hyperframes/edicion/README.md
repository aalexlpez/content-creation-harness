# VID-0004 · Edición

El vídeo real de Plan B con el estilo de VID-0003 v07 (base estándar de `/edicion`, dirección v2 de [MOTION §10](../../../../guias/MOTION.md)). Cambian los datos; los componentes y las curvas son los de la base.

## Cómo se genera

Desde esta carpeta, con `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`:

1. `python preparar.py`: corte desde el original en Log (LUT `estudio_log_v03`, ventana 1440×2560), recursos, música y `palabras.js`.
2. `python preparar.py --mates`: siluetas para «ENERO» y «ESTE AÑO» (≈ 10 min).
3. `node demo/grabar.mjs ../../media/trabajo/demo_real/toma1` (variables `NPXNM` y `CHROME`) y copia a `assets/demo_real.mp4` con 0,8 s del último fotograma.
4. `npx hyperframes@0.9.42 render . -q delivery -o ../../media/trabajo/edicion_vNN_imagen.mp4` y `python mezcla.py ../../media/trabajo/edicion_vNN_imagen.mp4 ../../media/trabajo/edicion_vNN`.

## Diferencias con la base

| Qué | Por qué |
|---|---|
| Texto de pecho en y 1205–1530 (antes 1035–1475) | La cara queda más abajo (y 680–1130) con la ventana que eligió Ale |
| Teléfono flotante a la izquierda y etiqueta «cerobytes» a la derecha | El cuadro de la pared ocupa la derecha |
| R02 y R04 como tarjetas de 318×440 sobre la pared | En el pecho taparían la boca; R02 era a pantalla completa hasta la v02 (Ale) |
| Pared oscurecida al 50 % detrás de «ENERO» y «ESTE AÑO» | La pared ya es azul, casi del color de la Señal |
| «Plan B» nace entre las manos, ya abiertas | Ale abre las manos en «Por eso», antes de decir «Plan B» |
| «hice» y «una» separadas 300 px | En la base se montan: con `right: 0`, mover `left` desplaza el centro solo la mitad |
| CTA con «Plan B · gratis y sin cuenta» | Los 2,2 s finales que pidió Ale para mostrar información |
