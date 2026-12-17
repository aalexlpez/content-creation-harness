"""Mezcla de VID-0004. Dos másteres (AV-012, propuesta): sin música y con música.

Uso: python mezcla.py <video_sin_sonido.mp4> <salida_base>
  <salida_base>_sin_musica.mp4  voz + efectos (para poner el sonido de tendencia dentro de cada app)
  <salida_base>.mp4             voz + efectos + música montada por compases (media/trabajo/musica.wav, de preparar.py)
  <salida_base>_mezcla.json     registro de efectos y niveles

Receta (la de VID-0002 v06f, MOTION §6):
  - Voz: la voz MEJORADA de Ale (media/trabajo/voz.wav), subida a −17,4 LUFS antes de mezclar (los picos de los
    efectos están calibrados contra ese nivel) y con una compresión suave.
  - Efectos reales del banco de Pixabay de Ale (AV-008, AV-011): cada uno recortado a su tramo audible y con el pico
    1 fotograma después del evento. Pocos: un toque por cada toque real de la app, un sonido por tarjeta y los tres
    golpes de los picos. Los cortes de los recursos van a tiempo de la música y no llevan efecto.
  - Música 6 dB bajo la voz, baja ≈ 3 dB cuando hablas (sidechaincompress) y sube 2 dB donde no hay voz. En la demo se hunde
    (INMERSION: −9 dB y sin agudos) y vuelve a nivel completo al regresar a cámara. Mezcla final a −14 LUFS con limitador (pico ≤ −1 dBFS).
Solo biblioteca estándar + ffmpeg.
"""
import array, json, math, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import preparar  # noqa: E402  (D, BANCO, rutas)

BANCO = preparar.BANCO
VOZ = os.path.join(preparar.TRABAJO, "voz.wav")
MUS = os.path.join(preparar.TRABAJO, "musica.wav")
D = preparar.D
FPS, SR = 30.0, 48000
VOZ_OBJ = -17.4
MUS_DB = 6.0                        # v06: con 13 dB (y ≈ 5 de bajada al hablar) la música no se oía en el celular
DUCK = dict(threshold=0.05, ratio=2.5, attack=80, release=400)   # baja ≈ 3 dB al hablar: queda ≈ 9 dB bajo la voz
# Inmersión en la demo (Ale, 2026-12-15): la música se hunde cuando crece el celular y vuelve cuando regresa la cara.
# (empieza a bajar, abajo, empieza a subir, arriba, dB, corte de agudos en Hz)
INMERSION = (11.00, 11.70, 23.00, 23.40, -9.0, 1800)
SUBE = [(3.66, 4.26, 2.0), (19.52, 20.15, 2.0), (27.20, 40.0, 2.0)]   # tn: sin voz, la música sube: tras «app» (pico 1), el plan (pico 2) y la cola

TAP = ("screen-tap.mp3", 0.40, 0.70)
POP = ("pop.mp3", 0.19, 0.31)
BUB = ("pop-universfield-bubble.mp3", 0.0, 0.18)
LAPIZ = ("pencil_scribble_short.mp3", 0.0, 0.29)
def toque(t, db, nota):
    return (t, TAP[0], TAP[1], TAP[2], db, nota)
def nodo(t, k, db, nota):
    f = POP if k == 0 else BUB
    return (t, f[0], f[1], f[2], db, nota)
def flecha(t, db=-21):
    return (t, LAPIZ[0], LAPIZ[1], LAPIZ[2], db, "flecha que se dibuja")

# (tn, archivo, recorte inicio, recorte fin, pico objetivo dBFS, nota). «pk-0.05» = empieza 0,05 s antes del pico.
CUES = [
    # S01 · confesión
    nodo(0.34, 1, -20, "promesa en pantalla (barrido)"),
    nodo(1.08, 0, -15, "B · «METAS» cae con impacto"),
    (1.50, "whoosh_esquiva.mp3", 0.0, 0.53, -21, "C · «ENERO» se junta detrás de la cabeza"),
    nodo(3.04, 0, -17, "D · «hice» sube"),
    nodo(3.22, 0, -16, "D · «una» sube"),
    nodo(3.45, 0, -14, "pico 1: «APP» en caja con el barrido diagonal (la batería entra a la vez)"),
    (3.45, "whoosh_fast-simple-chop.mp3", 0.0, 0.55, -19, "el teléfono Plan B entra"),
    # S02 · el motivo
    nodo(4.28, 1, -17, "R02: tarjeta junto a la cara"),
    (5.02, "iphone_typing.mp3", 2.58, 3.00, -17, "Máquina: «GANAS» se escribe (por su inicio)"),
    (6.14, "whoosh_fast-simple-chop.mp3", 0.0, 0.55, -21, "Barrido: «PLANEÉ»"),
    nodo(6.76, 1, -17, "R04: tarjeta junto a la cara"),
    # S03 · Plan B
    (8.20, "whoosh_fast-simple-chop.mp3", 0.0, 0.55, -19, "E · «POR ESO HICE» entra en dos mitades"),
    nodo(8.28, 0, -18, "etiqueta cerobytes"), flecha(8.62),
    (8.98, "benkirb-shine.mp3", 0.0, 1.20, -20, "F · «Plan B» nace entre las manos"),
    nodo(9.26, 1, -17, "MINIAPP 01"),
    (9.87, "scribble-pencil.mp3", 0.3, 0.75, -18, "G · el contorno de «GRATIS» se dibuja (por su inicio)"),
    nodo(10.20, 1, -15, "G · el degradado llena «GRATIS»"),
    (11.30, "whoosh_basico.mp3", 0.0, 0.94, -17, "el teléfono flotante crece hasta ser el celular de la demo"),
    # S04–S06 · demo de la app real: solo 4 toques con sonido (meta, «No tuve tiempo», «Ver mi plan», recordatorio)
    toque(12.15, -13, "«Hacer ejercicio»"),
    (12.66, "page-turn.mp3", 0.0, 0.55, -20, "la app te lleva a febrero"),
    toque(13.45, -11, "«No tuve tiempo»"),
    (15.90, "iphone_typing.mp3", 2.58, 2.58 + (17.42 - 15.90), -15, "tecleo «llego a casa después de las 20:00» (por su inicio, todo el tecleo)"),
    (17.90, "iphone_typing.mp3", 5.19, 5.19 + (19.12 - 17.90), -15, "tecleo «hago 5 minutos de estiramientos» (por su inicio, todo el tecleo)"),
    toque(19.34, -13, "«Ver mi plan»"),
    (19.58, "magic-spell.mp3", 0.0, 1.60, -15, "pico 2: aparece el plan con el estribillo 2"),
    toque(20.62, -14, "«Agregar recordatorio»"),
    (21.10, "new-notification.mp3", 0.0, 1.38, -17, "hora 20:00: el recordatorio"),
    (21.64, "whoosh_basico.mp3", 0.0, 0.58, -19, "baja hasta el fondo de pantalla"),
    (23.00, "whoosh_fast-simple-chop.mp3", 0.0, 0.55, -17, "el celular se encoge hasta el teléfono flotante"),
    nodo(23.37, 0, -17, "el teléfono vuelve"),
    # S07 · cierre
    (23.55, "whoosh_esquiva.mp3", 0.0, 0.53, -21, "«ESTE AÑO» se junta detrás de la cabeza"),
    nodo(24.50, 0, -16, "H · «ENERO» cae"),
    (24.68, "whoosh_fast-simple-chop.mp3", 0.0, 0.55, -16, "H · la barra «/» corta «ENERO»"),
    (25.18, "cinematic-riser-impact.mp3", "pk-0.05", 3.21, -12, "pico 3: I · «¿Y tú?» con eco, tras 0,63 s de silencio de la música"),
    nodo(26.02, 1, -17, "J · la tarjeta del CTA sube"),
    nodo(26.30, 0, -15, "«sí.» del acento final"),
    (26.90, "mouse-click-sfx.mp3", 0.0, 0.25, -18, "J · se pulsa el botón en «perfil»"),
    nodo(27.38, 1, -19, "J · «Plan B · gratis y sin cuenta»"),
]


def run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")


def pcm(path, a=0.0, b=None):
    args = ["ffmpeg", "-v", "error", "-ss", f"{a}", "-i", path]
    if b is not None:
        args += ["-t", f"{max(0.01, b - a)}"]
    args += ["-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]
    raw = subprocess.run(args, capture_output=True).stdout
    x = array.array("h"); x.frombytes(raw[: len(raw) // 2 * 2]); return x


def peak(x):
    if not x:
        return 0, 1
    i = max(range(len(x)), key=lambda k: abs(x[k])); return i, abs(x[i]) or 1


def lufs(args):
    e = run(["ffmpeg", "-hide_banner", "-nostats", *args, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])


def mezclar(vI, musica, destino, work, log):
    inputs, filt, labels = ["-i", VOZ], [], []
    gv = VOZ_OBJ - vI
    filt.append(f"[0:a]aresample=48000,aformat=channel_layouts=mono,volume={gv:.2f}dB,"
                f"acompressor=threshold=-18dB:ratio=2:attack=10:release=150:makeup=1,apad=whole_dur={D}"
                + (",asplit=2[vm][vk]" if musica else "[vm]"))
    labels.append("[vm]")
    for t, f, a, b, pk_db, note in CUES:
        path = BANCO + f
        if isinstance(a, str):
            x = pcm(path); i, _ = peak(x); a = max(0.0, i / SR + float(a[2:]))
        x = pcm(path, a, b)
        i, p = peak(x)
        lag = i / SR
        start = t + 1 / FPS - lag
        if "por su inicio" in note:                    # sonidos continuos (tecleo): empiezan con la acción
            start = t
        if "por su final" in note:
            start = t - (b - a)
        gain = pk_db - 20 * math.log10(p / 32768)
        d = max(0, int(round(start * 1000)))
        inputs += ["-ss", f"{a}", "-t", f"{b - a}", "-i", path]
        k = len(labels)
        filt.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=mono,afade=t=out:st={max(0, b - a - 0.04):.3f}:d=0.04,volume={gain:.2f}dB,adelay={d}|{d}[s{k}]")
        labels.append(f"[s{k}]")
        if musica:
            log.append({"tn": round(t, 3), "archivo": f, "recorte": [round(a, 3), round(b, 3)], "pico_en": round(lag, 3),
                        "entra": round(start, 3), "pico_dbfs": pk_db, "nota": note})
    if musica:
        mI, _ = lufs(["-i", MUS])
        mg = (VOZ_OBJ - MUS_DB) - mI
        inputs += ["-i", MUS]; k = len(labels)
        a0, a1, b0, b1, idb, fc = INMERSION
        w = f"(clip((t-{a0})/{a1 - a0:.3f},0,1)*(1-clip((t-{b0})/{b1 - b0:.3f},0,1)))"          # 0 fuera, 1 dentro de la demo
        sube = "".join(f"+{db}*clip((t-{a - 0.08:.2f})/0.08,0,1)*(1-clip((t-{b:.2f})/0.25,0,1))" for a, b, db in SUBE)
        filt.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=mono,volume={mg:.2f}dB,volume='pow(10,(0{sube})/20)':eval=frame,asplit[m1][m2]")
        filt.append(f"[m1]volume='1-{w}':eval=frame[seca]")
        filt.append(f"[m2]lowpass=f={fc}:p=1,volume='{w}*{10 ** (idb / 20):.4f}':eval=frame[honda]")
        filt.append("[seca][honda]amix=inputs=2:normalize=0:duration=first,asetnsamples=256[mus]")
        filt.append(f"[mus][vk]sidechaincompress=threshold={DUCK['threshold']}:ratio={DUCK['ratio']}:attack={DUCK['attack']}:release={DUCK['release']}:makeup=1[musd]")
        labels.append("[musd]")
        log.append({"musica_lufs": mI, "musica_ganancia_db": round(mg, 2), "bajada_al_hablar": DUCK, "sube": SUBE, "inmersion": INMERSION})
    filt.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=first,atrim=0:{D}[mix]")
    crudo = os.path.join(work, "cruda_" + ("musica" if musica else "sin") + ".wav")
    r = run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[mix]", "-ar", "48000", crudo])
    if r.returncode:
        print(r.stderr[-2500:]); sys.exit(1)
    I, _ = lufs(["-i", crudo])
    g = -14.0 - I
    for _ in range(3):
        run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=disabled", "-ar", "48000", destino])
        I2, P2 = lufs(["-i", destino])
        if abs(I2 + 14) <= 0.3:
            break
        g -= (I2 + 14)
    return I2, P2


def main(src, base):
    work = os.path.join(os.path.dirname(os.path.abspath(base)), "mezcla_tmp"); os.makedirs(work, exist_ok=True)
    vI, _ = lufs(["-i", VOZ])
    log, res = [], {}
    for musica, destino in ((False, base + "_sin_musica.mp4"), (True, base + ".mp4")):
        wav = os.path.join(work, "final_" + ("musica" if musica else "sin") + ".wav")
        I2, P2 = mezclar(vI, musica, wav, work, log)
        r = run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ac", "2", "-ar", "48000", "-shortest", destino])
        if r.returncode:
            print(r.stderr[-2500:]); sys.exit(1)
        res["con_musica" if musica else "sin_musica"] = {"lufs": I2, "pico_dbfs": P2, "archivo": os.path.basename(destino)}
        print(("con música" if musica else "sin música"), f"{I2:.1f} LUFS, pico {P2:.1f} dBFS -> {destino}")
    json.dump({"voz_lufs_original": vI, "voz_lufs_mezcla": VOZ_OBJ, "D": D, "masters": res,
               "efectos": [x for x in log if "archivo" in x], "musica": [x for x in log if "musica_lufs" in x]},
              open(base + "_mezcla.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len([x for x in log if "archivo" in x]), "efectos")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
