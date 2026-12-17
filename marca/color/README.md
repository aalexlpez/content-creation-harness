# Color

Herramientas de color de la serie. Por defecto, **sin filtro** (desde el 2026-11-20, set nuevo). El **look B** («cálido cinematográfico», elegido por Ale el 2026-11-19 para VID-0002) queda como referencia, que se aplica con ffmpeg en `videos/VID-0002/hyperframes/v06/preparar.py` (`LOOK_B` y `PIEL`). Reglas en [EDICION → Color](../../guias/EDICION.md#color) y ajustes de cámara en [SET → Configuración vigente](../../guias/SET.md#configuración-vigente-2026-11-19).

| Archivo | Qué es | Estado |
|---|---|---|
| `cine_calido_v02.cube` | LUT 3D (33³) para tomas Rec.709 del celular: levanta los medios tonos, curva en S con negros mate, sombras algo frías y luces cálidas, piel protegida (más cálida y saturada) y el resto −10 % de saturación | **En prueba.** Probado solo en una toma de oficina subexpuesta (2026-11-19); falta probarlo en el set |
| `estudio_v03.cube` | LUT 3D (33³) **estudio v03**: el look de v01 (el que Ale prefirió al ver los renders) más compresión **solo de las luces de la piel**: por encima de 0,66 de brillo, la piel baja un 45 % de lo que sobra y pierde algo de saturación. Frente ≈ 215/173/131 → 196/159/122; mejillas, pared y contraste como en v01 | **Vigente, en prueba** (2026-11-26) |
| `estudio_log_v03.cube` | Lo mismo en un solo paso para el **Galaxy S24+ en Log** (65³) | **Vigente, en prueba.** Fuera de Git: se regenera con el script |
| `estudio_v02.cube` | LUT 3D (33³) de **estudio v02** para tomas Rec.709, en orden de colorista: pared hacia gris neutro, +0,25 pasos, curva en S suave con **hombro que nunca llega al blanco** (las luces de piel se comprimen), piel +7 % solo en medios y hacia la línea de piel, fondo neutro −10 %, azules (luz RGB) −30 %, resto −8 % | Alternativa más clara y neutra; Ale prefirió el look de v01 (2026-11-26) |
| `estudio_log_v02.cube` | Lo mismo en un solo paso para el **Galaxy S24+ en Log** (65³) | Alternativa. Fuera de Git (deriva del LUT de Samsung): se regenera con el script |
| `estudio_v01.cube` | LUT 3D (33³) de **estudio** para tomas Rec.709: quita el azul de la pared, curva en S con negros densos y luces suaves, piel algo más cálida (+4 % de brillo), pared y techo neutros −8 % en medios-altos, azules −15 % | **Sustituido por v02**: calentaba la frente al borde del rojo (canal rojo 240–249 en el 1,3 % de la cara con luz lateral). Va encima del LUT oficial de Samsung |
| `estudio_log_v01.cube` | Lo mismo en un solo paso para el **Galaxy S24+ en Log** (65³): LUT oficial de Samsung + estudio | **Sustituido por v02.** Fuera de Git; `hacer_lut_estudio.py … v01` lo regenera |
| `samsung_log_a_rec709_v1.0.cube` | LUT oficial de Samsung, Log → Rec.709 (65³), descargado de la web de Samsung | Fuera de Git (no es nuestro). Si falta, Ale lo descarga y lo deja aquí con este nombre |
| `hacer_lut_estudio.py` | Genera los dos LUT de estudio: `python marca/color/hacer_lut_estudio.py marca/color/samsung_log_a_rec709_v1.0.cube` (v03; añadir `v01` o `v02` para las anteriores) | — |
| `hacer_lut.py` | Genera el `.cube` (solo biblioteca estándar): `python marca/color/hacer_lut.py marca/color/cine_calido_v02.cube` | — |

- **Uso:** CapCut (Ajustar → LUT), DaVinci Resolve, Premiere o ffmpeg (`-vf lut3d=marca/color/cine_calido_v02.cube`).
- **Galaxy S24+ en Log:** `estudio_log_v03.cube` y nada más.
- **LUT Cine oficiales de Samsung** (Blockbuster, Coming of Age, Romance y Thriller; Log → Rec.709, 65³, descargados por Ale el 2026-11-26 en `Downloads/SamsungLog_to_CineLUT_Rec709_v1.0`): probados en la cuarta calibración. Son looks de cine, no de estudio: Blockbuster vuelve la pared verde azulada, Coming of Age pone azul la camiseta, Thriller y Romance aplanan la piel. Ninguno se usa por defecto; si se quiere un vídeo con look de película, el menos agresivo es `Blockbuster_Neutral`, y se aplica **en lugar** de estudio, nunca encima. Nunca «cine cálido» sobre Log.
- **No se aplica encima del look B:** los dos hacen lo mismo y se suman.
- **No arregla la luz:** da color, no volumen. Con una toma oscura, primero exposición (SET).
- Si se cambia, se sube la versión del archivo (`cine_calido_v03.cube`) y se anota aquí.
