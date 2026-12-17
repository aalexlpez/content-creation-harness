"""LUT «estudio» para el Galaxy S24+ en Log. Solo biblioteca estándar.

Genera dos archivos por versión (vigente: v03):
  estudio_vNN.cube      entrada Rec.709 (después del LUT oficial de Samsung, o cualquier toma Rec.709)
  estudio_log_vNN.cube  entrada Samsung Log: el LUT oficial de Samsung + estudio en un solo paso (65³)

Uso:
  python marca/color/hacer_lut_estudio.py marca/color/samsung_log_a_rec709_v1.0.cube [v01|v02]

El LUT de Samsung (descargado de la web de Samsung) no se sube a Git; por eso estudio_log_vNN.cube
tampoco: se regenera con este script.

v03 (2026-11-26): el look de v01, que Ale prefirió al ver los renders, más una compresión solo de
las luces de la piel: por encima de 0,66 de brillo, la piel baja un 45 % de lo que sobra y pierde algo de
saturación. Corrige la frente brillante (softbox alto) sin tocar mejillas, pared ni contraste.

v02 (2026-11-26, medido sobre videos/calibracion/20261126_205116.mp4): pensado como grado de estudio
de entrevista, no como look de cine. Orden de colorista: neutralizar, contraste, piel, look sutil.
  - balance: pared hacia gris neutro (R +5 %, B -5 %), sin llegar a neutralizarla del todo
  - tono: +0,25 pasos de exposición en lineal, curva en S suave y hombro que nunca llega al blanco
    (máximo ≈ 0,955): las luces de la piel se comprimen en vez de quemarse (fallo de la v01)
  - piel: +7 % de brillo solo en medios (se apaga por encima de 0,65), tono hacia la línea de piel
    (≈ 22°), +6 % de saturación
  - fondo: neutros/fríos poco saturados -10 % en medios-altos; azules (luz RGB) -30 %; resto -8 %
  - look: sombras apenas frías, luces apenas cálidas

v01 (medido sobre videos/calibracion/20261126_195413 (2).mp4, ver guias/SET.md):
  - balance: quita el azul de la pared (R +3 %, B -5 %) sin volver naranja la piel
  - contraste: curva en S con pivote en medios, negros densos (no lechosos) y luces que caen suave
  - separación: tonos neutros/fríos poco saturados (pared, techo) bajan un 8 % en medios-altos;
    la piel sube un 4 %. Un LUT no puede viñetear: eso va en edición
  - color: piel algo más cálida y saturada, azules (luz RGB, camiseta) -15 %, resto -6 %;
    sombras hacia azul verdoso muy leve, luces neutras-cálidas
"""
import colorsys, math, os, sys

N_709 = 33
N_LOG = 65
DIR = os.path.dirname(os.path.abspath(__file__))


def leer_cube(path):
    tam, datos = None, []
    with open(path, encoding="ascii", errors="ignore") as f:
        for linea in f:
            p = linea.split()
            if not p or p[0].startswith("#"):
                continue
            if p[0] == "LUT_3D_SIZE":
                tam = int(p[1])
            elif p[0][0].isdigit() or p[0][0] in "-.":
                datos.append(tuple(float(v) for v in p[:3]))
    assert tam and len(datos) == tam ** 3, "LUT 3D no válido"
    return tam, datos


def muestrear(lut, r, g, b):
    """Interpolación trilineal en un LUT .cube (R varía más rápido)."""
    n, d = lut
    m = n - 1
    def eje(v):
        v = min(1.0, max(0.0, v)) * m
        i = min(int(v), m - 1)
        return i, v - i
    ri, fr = eje(r); gi, fg = eje(g); bi, fb = eje(b)
    out = [0.0, 0.0, 0.0]
    for db, wb in ((0, 1 - fb), (1, fb)):
        for dg, wg in ((0, 1 - fg), (1, fg)):
            for dr, wr in ((0, 1 - fr), (1, fr)):
                w = wb * wg * wr
                if w:
                    c = d[(ri + dr) + (gi + dg) * n + (bi + db) * n * n]
                    out[0] += w * c[0]; out[1] += w * c[1]; out[2] += w * c[2]
    return out


def curva(x):
    x = min(1.0, max(0.0, x))
    s = x * x * (3 - 2 * x)                    # S
    y = 0.6 * x + 0.4 * s                      # contraste medio-alto
    y = y if y < 0.85 else 0.85 + (y - 0.85) * 0.75   # luces caen suave
    return 0.012 + y * (0.965 - 0.012)         # negros densos, blancos sin quemar


def estudio(r, g, b):
    r, g, b = r * 1.03, g, b * 0.95            # balance: pared menos azul
    r, g, b = curva(r), curva(g), curva(b)
    l = 0.2126 * r + 0.7152 * g + 0.0722 * b
    som = (1 - l) ** 3
    luz = l ** 2
    r += -0.012 * som + 0.012 * luz
    g += 0.004 * som + 0.004 * luz
    b += 0.012 * som - 0.010 * luz
    r, g, b = [min(1, max(0, v)) for v in (r, g, b)]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    deg = h * 360

    def campana(centro, ancho):
        return math.exp(-(((deg - centro + 180) % 360 - 180) / ancho) ** 2)

    piel = campana(25, 20) * min(1.0, s / 0.12)          # naranjas con algo de saturación
    azul = campana(225, 30)
    s *= (0.94 + 0.12 * piel) * (1 - 0.15 * azul)
    if piel > 0.01:
        h = (h - 0.003 * piel) % 1.0
        v = min(1.0, v * (1 + 0.04 * piel))
    neutro = max(0.0, 1 - s / 0.18) * (1 - piel)          # pared, techo: poco saturado
    medios_altos = math.exp(-((v - 0.65) / 0.22) ** 2)
    v *= 1 - 0.08 * neutro * medios_altos
    return colorsys.hsv_to_rgb(h, s, v)


def _liso(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def curva_v02(x):
    x = min(1.0, max(0.0, x))
    lin = x ** 2.4 * 2 ** 0.25                 # +0,25 pasos en lineal
    x = min(1.0, lin) ** (1 / 2.4)
    s = x * x * (3 - 2 * x)
    y = 0.75 * x + 0.25 * s                    # contraste suave
    if y > 0.70:                               # hombro: se acerca a 0,955 sin tocarlo
        y = 0.70 + 0.255 * (1 - math.exp(-(y - 0.70) / 0.255))
    return 0.018 + y * (1 - 0.018)             # negro denso, no aplastado


def estudio_v02(r, g, b):
    r, g, b = r * 1.05, g, b * 0.95
    r, g, b = curva_v02(r), curva_v02(g), curva_v02(b)
    l = 0.2126 * r + 0.7152 * g + 0.0722 * b
    som, luz = (1 - l) ** 3, l ** 2
    r += -0.008 * som + 0.008 * luz
    b += 0.010 * som - 0.008 * luz
    r, g, b = [min(1, max(0, v)) for v in (r, g, b)]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    deg = h * 360

    def campana(centro, ancho):
        return math.exp(-(((deg - centro + 180) % 360 - 180) / ancho) ** 2)

    piel = campana(24, 18) * _liso(0.06, 0.16, s) * _liso(0.12, 0.30, v)
    azul = campana(235, 35)
    s *= (0.92 + 0.14 * piel) * (1 - 0.30 * azul)
    if piel > 0.01:
        h = (h + (22 / 360 - h) * 0.3 * piel) % 1.0            # hacia la línea de piel
        v = v * (1 + 0.07 * piel * (1 - _liso(0.65, 0.85, v)))
    neutro = (1 - _liso(0.06, 0.18, s)) * (1 - piel)
    v *= 1 - 0.10 * neutro * math.exp(-((v - 0.62) / 0.2) ** 2)
    return colorsys.hsv_to_rgb(h, s, min(v, 0.96))


def escribir(path, titulo, n, fn):
    with open(path, "w", encoding="ascii", newline="\n") as f:
        f.write(f'TITLE "{titulo}"\nLUT_3D_SIZE {n}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        m = n - 1
        for bi in range(n):
            for gi in range(n):
                for ri in range(n):
                    r, g, b = fn(ri / m, gi / m, bi / m)
                    f.write(f"{r:.6f} {g:.6f} {b:.6f}\n")


def estudio_v03(r, g, b):
    """v01 (el look que Ale prefiere) + compresión solo de las luces de la piel (frente brillante)."""
    r, g, b = estudio(r, g, b)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    deg = h * 360
    piel = math.exp(-(((deg - 25 + 180) % 360 - 180) / 22) ** 2) * _liso(0.08, 0.18, s)
    if piel > 0.01 and v > 0.66:
        v = v - (v - 0.66) * 0.45 * piel           # frente 0,84 -> ~0,76; mejillas (< 0,66) intactas
        s = s * (1 - 0.08 * piel * _liso(0.66, 0.9, v))   # menos naranja en el brillo
    return colorsys.hsv_to_rgb(h, s, v)


VERSIONES = {"v01": estudio, "v02": estudio_v02, "v03": estudio_v03}


def main(samsung=None, version="v02"):
    fn = VERSIONES[version]
    escribir(os.path.join(DIR, f"estudio_{version}.cube"), f"cerobytes estudio {version} (Rec709)", N_709, fn)
    if samsung:
        lut = leer_cube(samsung)
        escribir(os.path.join(DIR, f"estudio_log_{version}.cube"), f"cerobytes estudio {version} (Samsung Log)",
                 N_LOG, lambda r, g, b: fn(*muestrear(lut, r, g, b)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None, sys.argv[2] if len(sys.argv) > 2 else "v03")
