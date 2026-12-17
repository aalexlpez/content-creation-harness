"""Materiales de la edición de VID-0004 (vídeo real de Plan B). Solo biblioteca estándar + ffmpeg.

Uso: python preparar.py            corte, recursos, música y palabras.js
     python preparar.py --mates    siluetas para las palabras detrás de la persona (remove-background; tarda minutos)

Parte de la base de VID-0003 (v07). Diferencias:
  - Toma en Samsung Log de 10 bits: LUT `estudio_log_v03.cube` y ventana de 1440×2560 (el zoom de 1,5× que eligió Ale).
    El corte se guarda a 1440×2560 (píxel a píxel) para que los acercamientos hasta 1,33× no pierdan nitidez.
  - TROZOS es el corte v03: el de Ale en CapCut, con las pausas ajustadas y 2,2 s de toma quieta al final.
  - La voz (media/trabajo/voz.wav) es la mejorada de Ale (`voz_corte_v02-mejorada-v2.wav`, desfase 0 ms medido), sin los
    0,167 s que tenía de más el v02 en el silencio antes de «¿Y tú?».
  - PALABRAS: Parakeet frase a frase, corregidas con los silencios medidos en la voz (−50 dB, ventanas de 5 ms).
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
VID = os.path.abspath(os.path.join(AQUI, "..", ".."))
REPO = os.path.abspath(os.path.join(VID, "..", ".."))
TRABAJO = os.path.join(VID, "media", "trabajo")
VIDEO = os.path.join(VID, "media", "originales", "20261214_210901.mp4")
BROLL_SRC = os.path.join(REPO, "videos", "VID-0003", "media", "originales", "broll")
LUT = "../../../../marca/color/estudio_log_v03.cube"      # relativo a AQUI (ffmpeg no admite «C:» dentro del filtro)
BANCO = os.environ.get("BANCO_AUDIOS", r"C:/Users/aalex/Documents/proyectos/referencias/banco_audios").rstrip("/\\") + "/"
PISTA = BANCO + "musica/top-flow-happy-rock.mp3"

FPS = 30
CROP = "1440:2560:256:666"
# (entrada en el original, fotogramas)
TROZOS = [(70.101, 115), (164.836, 124), (286.910, 104), (340.060, 124), (384.780, 128), (415.540, 105), (557.120, 179)]
D = round(sum(n for _, n in TROZOS) / FPS, 3)             # 29,3 s

# Recursos: código → (tn inicio, tn fin, entrada en el clip, modo)
BROLL = {
    "R02": (4.28, 5.93, 2.00, "over"),   # «Y no es falta de ganas»: zapatillas sin usar (4 golpes), tarjeta como R04 (Ale, v03)
    "R04": (6.76, 8.17, 1.00, "over"),   # «el día en que no las tengo»: tarjeta sobre la pared, junto a la cara
}

# Música (145 BPM). Tramos de la pista que se encadenan desde tn 0; None = silencio
SEG = [
    (3.235, 6.685),     # tn 0     → 3,45   intro mínima bajo la confesión
    (6.685, 11.645),    # tn 3,45  → 8,41   pico 1: entra la batería en «app»
    (12.475, 13.305),   # tn 8,41  → 9,24   relleno de 2 golpes
    (13.305, 23.645),   # tn 9,24  → 19,58  estribillo en la «B» de «Plan B», seguido bajo toda la demo
    (53.025, 57.995),   # tn 19,58 → 24,55  pico 2: estribillo 2 cuando aparece el plan
    None,               # tn 24,55 → 25,18  silencio antes de «¿Y tú?»
    (66.265, 70.385),   # tn 25,18 → 29,30  pico 3: golpe en «¿Y tú?» y 10 golpes hasta el final en seco
]
SILENCIO = 0.63

PALABRAS = [
    ["Muchas", 0.04, 0.24], ["veces", 0.24, 0.50], ["dejé", 0.52, 0.80], ["mis", 0.84, 1.06], ["metas", 1.08, 1.39], ["en", 1.40, 1.54],
    ["enero,", 1.56, 1.82], ["pero", 2.23, 2.36], ["este", 2.49, 2.62], ["año", 2.63, 2.90], ["hice", 3.04, 3.21], ["una", 3.22, 3.40], ["app.", 3.45, 3.67],
    ["Y", 4.28, 4.35], ["no", 4.36, 4.48], ["es", 4.49, 4.57], ["falta", 4.58, 4.85], ["de", 4.86, 5.00], ["ganas:", 5.02, 5.42], ["es", 5.43, 5.60],
    ["que", 5.66, 5.80], ["nunca", 5.82, 6.13], ["planeé", 6.14, 6.68], ["el", 6.70, 6.77], ["día", 6.78, 6.93], ["en", 6.94, 7.00], ["que", 7.01, 7.08],
    ["no", 7.09, 7.17], ["las", 7.18, 7.30], ["tengo.", 7.45, 7.71],
    ["Por", 8.22, 8.42], ["eso", 8.43, 8.58], ["hice", 8.59, 8.81], ["Plan", 8.95, 9.18], ["B.", 9.24, 9.43], ["Es", 9.71, 9.90], ["gratis", 9.93, 10.38],
    ["y", 10.47, 10.56], ["funciona", 10.61, 11.00], ["así.", 11.01, 11.20],
    ["Eliges", 11.69, 12.03], ["tu", 12.07, 12.21], ["meta,", 12.23, 12.50], ["qué", 12.71, 12.90], ["te", 12.95, 13.09], ["hizo", 13.11, 13.42],
    ["dejarla", 13.45, 13.97], ["y", 14.32, 14.39], ["escribes", 14.40, 14.76], ["tu", 14.85, 14.94], ["plan", 14.95, 15.11], ["B:", 15.13, 15.30],
    ["si", 15.83, 15.89], ["llego", 15.90, 16.26], ["a", 16.27, 16.34], ["casa", 16.35, 16.65], ["después", 16.67, 16.98], ["de", 16.99, 17.06],
    ["las", 17.07, 17.28], ["8,", 17.38, 17.74], ["hago", 17.87, 18.18], ["cinco", 18.19, 18.50], ["minutos", 18.51, 18.82], ["de", 18.83, 18.90],
    ["estiramientos.", 18.91, 19.48],
    ["Y", 20.18, 20.23], ["te", 20.24, 20.31], ["lo", 20.32, 20.43], ["llevas", 20.44, 20.75], ["a", 20.76, 20.85], ["tu", 20.86, 20.99],
    ["calendario", 21.00, 21.63], ["y", 21.64, 21.77], ["a", 21.78, 21.94], ["tu", 21.95, 22.20], ["fondo", 22.24, 22.59], ["de", 22.60, 22.71], ["pantalla.", 22.72, 23.04],
    ["Este", 23.59, 23.74], ["año", 23.75, 23.92], ["no", 23.93, 24.04], ["las", 24.05, 24.24], ["dejo", 24.25, 24.49], ["en", 24.50, 24.59], ["enero.", 24.60, 24.93],
    ["¿Y", 25.18, 25.29], ["tú?", 25.30, 25.54],
    ["El", 26.02, 26.09], ["link", 26.10, 26.38], ["está", 26.40, 26.54], ["en", 26.55, 26.65], ["mi", 26.66, 26.84], ["perfil.", 26.90, 27.11],
]

# Siluetas para las palabras escenario: (inicio tn, duración, archivo)
MATES = [(0.0, 3.8334, "persona_0_4.webm"), (23.3334, 1.9, "persona_23_25.webm")]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True, cwd=AQUI)


def corte(salida):
    ent, f = [], []
    for k, (a, n) in enumerate(TROZOS):
        ent += ["-ss", f"{a - 1:.4f}", "-t", f"{n / FPS + 2:.4f}", "-i", VIDEO]
        f.append(f"[{k}:v]trim=start={1 - 1/60:.5f},setpts=PTS-1/TB,fps={FPS}:start_time=0:round=near,trim=end_frame={n},"
                 f"setpts=PTS-STARTPTS,crop={CROP},format=gbrp10le,lut3d={LUT}:interp=tetrahedral,"
                 f"scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
                 f"setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv,setsar=1[v{k}]")
    f.append("".join(f"[v{k}]" for k in range(len(TROZOS))) + f"concat=n={len(TROZOS)}:v=1:a=0[v]")
    ffmpeg(*ent, "-filter_complex", ";".join(f), "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "medium",
           "-g", "30", "-keyint_min", "30", "-map_metadata", "-1", salida)


def recursos(assets):
    for code, (a, b, ss, modo) in BROLL.items():
        vf = ("scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" if modo == "full"
              else "crop=ih*0.84*318/440:ih*0.84:(iw-ow)/2:ih*0.16,scale=780:1080:flags=lanczos" if code == "R02"   # sin la franja blanca de arriba
              else "crop=ih*350/440:ih:(iw-ow)/2:0,scale=860:1080:flags=lanczos")
        ffmpeg("-ss", f"{ss}", "-t", f"{b - a + 0.25:.3f}", "-i", os.path.join(BROLL_SRC, code + ".mp4"), "-an", "-vf",
               vf + ",fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "14", "-g", "15", os.path.join(assets, code + ".mp4"))


def musica(salida):
    f, pos = [], 0.0
    for k, s in enumerate(SEG):
        if s is None:
            f.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{SILENCIO}[m{k}]"); pos += SILENCIO; continue
        a, b = s
        f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d={0.12 if k == 0 else 0.008},"
                 f"afade=t=out:st={b - a - 0.008:.3f}:d=0.008[m{k}]")
        print(f"  música: tn {pos:6.3f}  pista {a:7.3f}–{b:7.3f}"); pos += b - a
    f.append("".join(f"[m{i}]" for i in range(len(SEG))) + f"concat=n={len(SEG)}:v=0:a=1,apad=whole_dur={D},atrim=0:{D},"
             f"afade=t=out:st={D - 0.025:.3f}:d=0.025[m]")
    ffmpeg("-i", PISTA, "-filter_complex", ";".join(f), "-map", "[m]", "-ar", "48000", "-c:a", "pcm_s16le", salida)


def palabras(salida):
    juntas, acc = [], 0
    for _, n in TROZOS[:-1]:
        acc += n; juntas.append(round(acc / FPS, 3))
    datos = {"D": D, "juntas": juntas, "broll": {k: [v[0], v[1], v[3]] for k, v in BROLL.items()}}
    with open(salida, "w", encoding="utf-8") as f:
        f.write("// Generado por preparar.py: no editar a mano.\n")
        f.write("window.PALABRAS = " + json.dumps(PALABRAS, ensure_ascii=False) + ";\n")
        f.write("window.CORTE = " + json.dumps(datos) + ";\n")
    print(f"palabras.js: {len(PALABRAS)} palabras · juntas {juntas}")


def mates(assets):
    for a, d, nombre in MATES:
        tmp = os.path.join(TRABAJO, f"corte_{a:g}_{d:g}.mp4")
        ffmpeg("-ss", f"{a}", "-i", os.path.join(assets, "corte.mp4"), "-t", f"{d}", "-vf", "scale=1080:1920:flags=lanczos",
               "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-g", "30", tmp)
        r = subprocess.run(["npx", "--yes", "hyperframes@0.9.42", "remove-background", tmp, "-o", os.path.join(assets, nombre)], shell=os.name == "nt")
        if r.returncode:
            raise SystemExit(f"remove-background falló en {nombre}")
        os.remove(tmp)


def main():
    assets = os.path.join(AQUI, "assets"); os.makedirs(assets, exist_ok=True)
    if "--mates" in sys.argv:
        return mates(assets)
    palabras(os.path.join(AQUI, "palabras.js"))
    if "--datos" in sys.argv:
        return
    musica(os.path.join(TRABAJO, "musica.wav"))
    recursos(assets)
    corte(os.path.join(assets, "corte.mp4"))
    print(f"corte: {D} s")


if __name__ == "__main__":
    main()
