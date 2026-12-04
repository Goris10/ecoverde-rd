"""Genera las ilustraciones SVG del sitio (logo, favicon, escenas y especies).

Uso:  python herramientas/generar_imagenes.py
"""
from pathlib import Path

DESTINO = Path(__file__).resolve().parent.parent / 'core' / 'static' / 'core' / 'img'
DESTINO.mkdir(parents=True, exist_ok=True)


def guardar(nombre, contenido):
    (DESTINO / nombre).write_text(contenido.strip() + '\n', encoding='utf-8')


# ---------- Logo y favicon ----------
HOJA = '''
<circle cx="32" cy="32" r="30" fill="#8bc34a"/>
<path d="M18 44c0-16 12-26 30-26-1 18-11 30-26 30-1.5 0-3-.2-4-.6z" fill="#1f5f3a"/>
<path d="M16 50c6-9 14-16 24-22" stroke="#eef6ef" stroke-width="3" stroke-linecap="round" fill="none"/>
<circle cx="45" cy="16" r="5" fill="#f4b942"/>
'''
guardar('logo.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="EcoVerde RD">{HOJA}</svg>')
guardar('favicon.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{HOJA}</svg>')


# ---------- Escenas ----------
def escena(cielo1, cielo2, cuerpo, ancho=1600, alto=900):
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{cielo1}"/><stop offset="1" stop-color="{cielo2}"/>
    </linearGradient>
  </defs>
  <rect width="{ancho}" height="{alto}" fill="url(#cielo)"/>
  {cuerpo}
</svg>'''


def pino(x, y, s, color='#1f5f3a'):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-6" y="0" width="12" height="40" fill="#5d4037"/>'
            f'<polygon points="0,-150 -60,-40 60,-40" fill="{color}"/>'
            f'<polygon points="0,-110 -75,10 75,10" fill="{color}"/></g>')


def ave(x, y, s=1):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0 0q15-15 30 0q15-15 30 0" '
            f'stroke="#173f28" stroke-width="5" fill="none" stroke-linecap="round"/>')


bosque = (
    '<circle cx="1250" cy="220" r="90" fill="#fff3c4"/>'
    + ave(300, 200) + ave(420, 160, .7) + ave(980, 240, .8)
    + '<path d="M0 520 L300 260 L560 480 L860 220 L1180 470 L1400 300 L1600 430 V900 H0z" fill="#5b8f6b"/>'
    + '<path d="M0 620 Q400 480 800 600 T1600 560 V900 H0z" fill="#3f7a4f"/>'
    + ''.join(pino(x, 700 + (i % 3) * 25, .9 + (i % 2) * .3, ['#1f5f3a', '#2e7d4f', '#24553a'][i % 3])
              for i, x in enumerate(range(60, 1600, 130)))
    + '<path d="M0 790 Q500 720 900 800 T1600 780 V900 H0z" fill="#2b5a3a"/>'
    + '<path d="M650 900 Q760 800 700 760 Q820 800 900 900z" fill="#4fb3d9" opacity=".8"/>'
)
guardar('bosque.svg', escena('#9ed8f0', '#e6f6ff', bosque))

costa = (
    '<circle cx="300" cy="200" r="80" fill="#fff3c4"/>'
    + ave(900, 180) + ave(1000, 220, .7)
    + '<rect y="430" width="1600" height="470" fill="#0e7490"/>'
    + '<path d="M0 470 Q200 440 400 470 T800 470 T1200 470 T1600 470 V520 H0z" fill="#38a3c4"/>'
    + '<path d="M0 640 Q500 560 1000 650 T1600 620 V900 H0z" fill="#f2d7a0"/>'
    + '<g fill="#ff8a65">' + ''.join(
        f'<circle cx="{x}" cy="{560 + (x % 3) * 12}" r="{14 + x % 9}"/>' for x in range(120, 1500, 160)) + '</g>'
    + '<g transform="translate(1250 650)"><path d="M0 0 C10 -120 20 -200 60 -270" stroke="#6d4c41" stroke-width="18" fill="none"/>'
    + ''.join(f'<path d="M60 -270 q{dx} {dy} {dx*2} {dy+40}" stroke="#2e7d32" stroke-width="16" fill="none" stroke-linecap="round"/>'
              for dx, dy in [(60, -30), (-60, -30), (50, 10), (-50, 10), (0, -50)])
    + '</g>'
)
guardar('costa.svg', escena('#ffd59e', '#bfe8f7', costa))

fauna = (
    '<circle cx="1300" cy="200" r="120" fill="#fff3c4" opacity=".8"/>'
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="140" ry="70" fill="{c}"/>'
              for x, y, c in [(150, 120, '#2e7d4f'), (420, 60, '#3f8f5a'), (1450, 700, '#2e7d4f'),
                              (100, 800, '#24553a'), (1550, 420, '#3f8f5a')])
    + '<path d="M200 560 Q800 520 1400 600" stroke="#6d4c41" stroke-width="28" fill="none" stroke-linecap="round"/>'
    # Cotorra
    + '<g transform="translate(800 400)">'
      '<ellipse cx="0" cy="40" rx="85" ry="120" fill="#43a047"/>'
      '<path d="M-40 120 L-20 260 L20 260 L40 120z" fill="#1565c0"/>'
      '<ellipse cx="-50" cy="60" rx="45" ry="90" fill="#2e7d32" transform="rotate(15 -50 60)"/>'
      '<circle cx="0" cy="-80" r="65" fill="#43a047"/>'
      '<ellipse cx="0" cy="-115" rx="45" ry="20" fill="#fafafa"/>'
      '<ellipse cx="10" cy="-50" rx="35" ry="25" fill="#e53935"/>'
      '<circle cx="25" cy="-85" r="12" fill="#fff"/><circle cx="28" cy="-85" r="6" fill="#111"/>'
      '<path d="M55 -80 Q95 -70 70 -35 Q60 -55 50 -55z" fill="#f5d5a0"/>'
      '<path d="M-30 155 l-10 25 M10 155 l10 25" stroke="#455a64" stroke-width="8"/>'
      '</g>'
)
guardar('fauna.svg', escena('#b3e5c6', '#e8f7ee', fauna))

equipo = (
    '<path d="M0 650 Q800 560 1600 650 V900 H0z" fill="#6fae5b"/>'
    + '<g transform="translate(800 640)"><rect x="-10" y="-160" width="20" height="160" fill="#6d4c41"/>'
      '<circle cx="0" cy="-200" r="90" fill="#2e7d4f"/><circle cx="-70" cy="-150" r="60" fill="#43a047"/>'
      '<circle cx="70" cy="-150" r="60" fill="#43a047"/></g>'
    + ''.join(
        f'<g transform="translate({x} 560)"><circle cx="0" cy="-90" r="38" fill="#ffcc99"/>'
        f'<path d="M-50 60 Q-50 -40 0 -40 Q50 -40 50 60z" fill="{c}"/>'
        f'<path d="M-38 -110 Q0 -150 38 -110" fill="#4e342e"/></g>'
        for x, c in [(420, '#0e7490'), (590, '#f4b942'), (1010, '#7b5ea7'), (1180, '#ef6c00')])
    + '<path d="M620 650 q40 -30 80 0" stroke="#5d4037" stroke-width="10" fill="none"/>'
)
guardar('equipo.svg', escena('#cdeffd', '#f3fbff', equipo, alto=900))

manglar = (
    '<rect y="520" width="1600" height="380" fill="#2c8c99"/>'
    + ''.join(
        f'<g transform="translate({x} 520)">'
        + ''.join(f'<path d="M0 0 Q{d} 60 {d*1.6} 140" stroke="#5d4037" stroke-width="10" fill="none"/>'
                  for d in (-60, -25, 25, 60))
        + f'<rect x="-8" y="-180" width="16" height="190" fill="#5d4037"/>'
          f'<ellipse cx="0" cy="-220" rx="150" ry="90" fill="{c}"/></g>'
        for x, c in [(250, '#2e7d32'), (700, '#388e3c'), (1150, '#2e7d32'), (1500, '#43a047')])
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="8" fill="#ffb74d"/>' for x, y in [(450, 720), (930, 800), (1300, 690)])
)
guardar('manglar.svg', escena('#a7e3d6', '#e9f9f5', manglar))

reciclaje = (
    '<rect y="680" width="1600" height="220" fill="#cfd8dc"/>'
    + ''.join(
        f'<g transform="translate({x} 680)"><rect x="-110" y="-300" width="220" height="300" rx="20" fill="{c}"/>'
        f'<rect x="-125" y="-330" width="250" height="40" rx="12" fill="{c}" opacity=".85"/>'
        f'<text x="0" y="-130" text-anchor="middle" font-family="Arial" font-size="48" font-weight="700" fill="#fff">{t}</text></g>'
        for x, c, t in [(350, '#1e88e5', 'PAPEL'), (650, '#fdd835', 'PLÁSTICO'), (950, '#43a047', 'VIDRIO'), (1250, '#8d6e63', 'ORGÁNICO')])
    + '<g transform="translate(800 200)" fill="none" stroke="#2e7d4f" stroke-width="26" stroke-linecap="round">'
      '<path d="M-80 40 A100 100 0 0 1 20 -95"/><path d="M80 40 A100 100 0 0 1 -60 90"/><path d="M60 -80 A100 100 0 0 1 60 60"/></g>'
)
guardar('reciclaje.svg', escena('#e3f2fd', '#ffffff', reciclaje))

sargazo = (
    '<circle cx="1300" cy="180" r="90" fill="#fff3c4"/>'
    + '<rect y="420" width="1600" height="480" fill="#1b8fae"/>'
    + '<path d="M0 560 Q400 500 800 570 T1600 540 V600 H0z" fill="#8d6e3a" opacity=".85"/>'
    + '<path d="M0 680 Q500 600 1000 690 T1600 660 V900 H0z" fill="#f2d7a0"/>'
    + '<path d="M0 700 Q400 650 800 710 T1600 690 V740 H0z" fill="#7a5b2a"/>'
    + ''.join(f'<circle cx="{x}" cy="{570 + (x % 5) * 6}" r="9" fill="#a1887f"/>' for x in range(40, 1600, 70))
)
guardar('sargazo.svg', escena('#ffe0b2', '#d6f0fb', sargazo))

plastico = (
    '<rect y="380" width="1600" height="520" fill="#0e7490"/>'
    + '<path d="M0 420 Q200 390 400 420 T800 420 T1200 420 T1600 420 V460 H0z" fill="#38a3c4"/>'
    + ''.join(
        f'<g transform="translate({x} {y}) rotate({r})"><rect x="-22" y="-70" width="44" height="120" rx="14" fill="#e0f7fa" opacity=".9"/>'
        f'<rect x="-12" y="-92" width="24" height="24" rx="4" fill="#ef5350"/></g>'
        for x, y, r in [(300, 600, 20), (650, 720, -35), (1000, 560, 60), (1300, 760, -10)])
    + '<path d="M450 800 q40 -60 80 0 q40 60 80 0" stroke="#e0f7fa" stroke-width="10" fill="none" opacity=".8"/>'
    + '<g transform="translate(1150 650)"><ellipse rx="110" ry="70" fill="#558b2f"/>'
      '<circle cx="120" cy="-10" r="35" fill="#689f38"/><path d="M-80 40 l-50 40 M80 40 l50 40 M-70 -40 l-50 -40 M70 -40 l50 -40" stroke="#689f38" stroke-width="22" stroke-linecap="round"/></g>'
)
guardar('plastico.svg', escena('#b3e5fc', '#e1f5fe', plastico))


# ---------- Especies (tarjetas ilustradas) ----------
ESPECIES = {
    'cotorra':      ('#43a047', '#c8e6c9', 'ave'),
    'cigua':        ('#6d8b3a', '#f1f8e9', 'ave'),
    'solenodonte':  ('#8d6e63', '#efebe9', 'mamifero'),
    'hutia':        ('#795548', '#f3e5d8', 'mamifero'),
    'iguana':       ('#78909c', '#eceff1', 'reptil'),
    'ricordi':      ('#5d7a52', '#e8f5e9', 'reptil'),
    'manati':       ('#607d8b', '#d9f1f7', 'marino'),
    'carey':        ('#a1662f', '#d9f1f7', 'tortuga'),
    'caoba':        ('#2e7d32', '#e8f5e9', 'arbol'),
    'pino':         ('#1f5f3a', '#e3f2e8', 'pino'),
    'rosa':         ('#ec407a', '#fce4ec', 'flor'),
    'mangle':       ('#388e3c', '#d9f1f7', 'mangle'),
}

FIGURAS = {
    'ave': '<ellipse cx="0" cy="20" rx="60" ry="85" fill="{c}"/><circle cx="0" cy="-70" r="45" fill="{c}"/>'
           '<circle cx="15" cy="-78" r="9" fill="#fff"/><circle cx="17" cy="-78" r="4" fill="#111"/>'
           '<path d="M42 -72 Q70 -62 48 -45z" fill="#f4b942"/><path d="M-30 100 L-10 170 L20 170 L30 100z" fill="{c}"/>',
    'mamifero': '<ellipse cx="0" cy="30" rx="120" ry="65" fill="{c}"/><ellipse cx="110" cy="0" rx="55" ry="38" fill="{c}"/>'
                '<path d="M155 5 Q200 15 160 25z" fill="#f8bbd0"/><circle cx="120" cy="-10" r="7" fill="#111"/>'
                '<path d="M-115 40 Q-190 60 -200 20" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round"/>'
                '<rect x="-70" y="80" width="18" height="35" fill="{c}"/><rect x="50" y="80" width="18" height="35" fill="{c}"/>',
    'reptil': '<ellipse cx="0" cy="20" rx="130" ry="50" fill="{c}"/><ellipse cx="130" cy="0" rx="55" ry="35" fill="{c}"/>'
              '<circle cx="145" cy="-10" r="8" fill="#ffeb3b"/><path d="M-120 25 Q-230 40 -260 -10" stroke="{c}" stroke-width="20" fill="none" stroke-linecap="round"/>'
              '<path d="M-90 -25 l15 -25 l15 25 l15 -25 l15 25 l15 -25 l15 25 l15 -25 l15 25" fill="#455a64"/>'
              '<rect x="-80" y="55" width="20" height="45" fill="{c}"/><rect x="60" y="55" width="20" height="45" fill="{c}"/>',
    'marino': '<ellipse cx="0" cy="0" rx="170" ry="75" fill="{c}"/><circle cx="150" cy="-10" r="8" fill="#111"/>'
              '<path d="M-160 0 Q-240 -60 -250 0 Q-240 60 -160 0z" fill="{c}"/><ellipse cx="40" cy="70" rx="40" ry="18" fill="{c}"/>',
    'tortuga': '<ellipse cx="0" cy="0" rx="130" ry="90" fill="{c}"/>'
               '<path d="M-60 -40 L0 -70 L60 -40 L60 30 L0 60 L-60 30z" fill="#d7a35d" opacity=".7"/>'
               '<circle cx="155" cy="-5" r="38" fill="#8d6e63"/><circle cx="170" cy="-15" r="6" fill="#111"/>'
               '<ellipse cx="80" cy="95" rx="60" ry="22" fill="#8d6e63" transform="rotate(25 80 95)"/>'
               '<ellipse cx="80" cy="-95" rx="60" ry="22" fill="#8d6e63" transform="rotate(-25 80 -95)"/>',
    'arbol': '<rect x="-18" y="0" width="36" height="160" fill="#6d4c41"/><circle cx="0" cy="-60" r="110" fill="{c}"/>'
             '<circle cx="-90" cy="0" r="70" fill="{c}"/><circle cx="90" cy="0" r="70" fill="{c}"/>',
    'pino': '<rect x="-14" y="80" width="28" height="90" fill="#6d4c41"/><polygon points="0,-180 -90,-20 90,-20" fill="{c}"/>'
            '<polygon points="0,-110 -120,80 120,80" fill="{c}"/>',
    'flor': '<path d="M0 60 L0 170" stroke="#388e3c" stroke-width="12"/>'
            + ''.join(f'<ellipse cx="0" cy="-45" rx="32" ry="55" fill="{{c}}" transform="rotate({a})"/>' for a in range(0, 360, 60))
            + '<circle r="28" fill="#ffd54f"/>',
    'mangle': ''.join(f'<path d="M0 30 Q{d} 90 {d*1.7} 170" stroke="#5d4037" stroke-width="10" fill="none"/>' for d in (-70, -30, 30, 70))
              + '<rect x="-10" y="-60" width="20" height="100" fill="#5d4037"/><ellipse cx="0" cy="-110" rx="150" ry="85" fill="{c}"/>',
}

for nombre, (color, fondo, figura) in ESPECIES.items():
    guardar(f'esp-{nombre}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <rect width="800" height="600" fill="{fondo}"/>
  <circle cx="660" cy="110" r="70" fill="#fff" opacity=".6"/>
  <path d="M0 500 Q400 440 800 500 V600 H0z" fill="{color}" opacity=".25"/>
  <g transform="translate(400 320)">{FIGURAS[figura].format(c=color)}</g>
</svg>''')

# Imagen por defecto para especies nuevas creadas desde el admin
guardar('especie.svg', (DESTINO / 'esp-caoba.svg').read_text(encoding='utf-8'))

print('Imágenes generadas en', DESTINO)
