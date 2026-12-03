"""Semana 4 · Carrusel de la guía "¿Se pueden agendar citas por WhatsApp?".

Serie "Útil para guardar". Desde el 3 dic 2026 cada guía de citara.com.co/guias se vuelve un carrusel cuando
ya está publicada (citara-web/docs/CONTENIDO.md §9). Texto aprobado por Andrés el 3 dic 2026.
Fuentes del texto:
- La guía publicada: citara-web/app/guias/agendar-citas-por-whatsapp/page.tsx (tres formas de hacerlo, "la agenda
  manda", cuándo entra una persona, configuración paso a paso).
- La portada (citara-web/app/page.tsx, PR #48): "Los horarios los calcula el sistema con tu agenda, no la IA."
Sin escenas de ejemplo, así que no lleva "Vista ilustrativa".
"""
from pathlib import Path

ROOT = Path(__file__).parent / "src"
A = "../../assets"
N = 7
HEAD = """<!doctype html><html><head><meta charset="utf-8"><meta name="size" content="1080x1350">
<link rel="stylesheet" href="../base.css"><style>:root{{--w:1080px;--h:1350px}}
.row{{display:flex;gap:28px;align-items:flex-start;padding:30px 0;border-top:1px solid rgba(46,64,82,.12)}}
.num{{flex:none;width:62px;height:62px;border-radius:50%;background:var(--salvia-2);color:var(--petroleo);display:grid;place-items:center;font-family:Unbounded;font-weight:600;font-size:28px}}
.t{{font-family:Unbounded;font-weight:600;font-size:38px;letter-spacing:-.02em;line-height:1.15}}
.d{{font-size:31px;line-height:1.36;opacity:.78;margin-top:8px}}
</style></head><body><div class="canvas {cls}">{body}</div></body></html>"""


def page(name, body, cls=""):
    d = ROOT / "w4-carrusel"; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}.html").write_text(HEAD.format(body=body, cls=cls), encoding="utf-8")


def dots(i, dark=False):
    on = "var(--naranja)" if dark else "var(--petroleo)"
    off = "rgba(251,254,249,.3)" if dark else "rgba(46,64,82,.18)"
    return "".join(f'<span style="display:inline-block;height:10px;border-radius:5px;margin-left:10px;width:{40 if k == i else 10}px;background:{on if k == i else off}"></span>' for k in range(N))


def head(label):
    return f"""<div style="position:absolute;left:90px;right:90px;top:92px;display:flex;justify-content:space-between;align-items:center">
  <div class="eyebrow">{label}</div><img src="{A}/citara-simbolo-claro.svg" style="width:78px"></div>"""


def rows(items, numbered=True, size="t"):
    out = []
    for k, (t, d) in enumerate(items):
        last = ' style="border-bottom:1px solid rgba(46,64,82,.12)"' if k == len(items) - 1 else ""
        badge = f'<div class="num">{k + 1}</div>' if numbered else ""
        desc = f'<div class="d">{d}</div>' if d else ""
        out.append(f'<div class="row"{last}>{badge}<div style="padding-top:6px"><div class="{size}">{t}</div>{desc}</div></div>')
    return "".join(out)


LABEL = "Guía"

# ---------- 1. Portada ----------
page("01", f"""
<img class="logo" src="{A}/citara-oscuro.svg" style="position:absolute;left:90px;top:96px;width:250px">
<div style="position:absolute;left:90px;right:90px;top:330px">
  <div class="eyebrow">Guía</div>
  <div class="h1" style="font-size:96px;margin-top:34px">¿Se pueden agendar citas por <b>WhatsApp?</b></div>
  <div class="body" style="margin-top:48px;color:var(--salvia);max-width:860px">Sí. Y sin perder el control de tu agenda.</div>
</div>
<div style="position:absolute;left:90px;bottom:96px;font-weight:600;font-size:28px;color:var(--naranja)">Desliza →</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(0, True)}</div>""", cls="dark")

# ---------- 2. Tres formas ----------
page("02", head(LABEL) + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:80px">Tres formas <b>de hacerlo.</b></div>
<div style="position:absolute;left:90px;right:90px;top:500px">{rows([
    ("Manual", "Tu equipo responde y anota cada cita."),
    ("Con un agente", "Responde al instante y registra la cita."),
    ("Mixta", "El agente lo rutinario, tu equipo lo delicado."),
])}</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(1)}</div>""")

# ---------- 3. La agenda manda ----------
page("03", head(LABEL) + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:88px">La agenda <b>manda.</b></div>
<div style="position:absolute;left:90px;right:90px;top:540px;background:var(--salvia-3);border-left:10px solid var(--naranja);border-radius:0 24px 24px 0;padding:48px 52px">
  <div style="font-family:Unbounded;font-weight:500;font-size:50px;letter-spacing:-.03em;line-height:1.2">La cita existe cuando está en la agenda, no cuando alguien dijo «listo» en el chat.</div>
</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(2)}</div>""")

# ---------- 4. La IA y los horarios ----------
page("04", head(LABEL) + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:74px">¿Y si la IA se equivoca <b>de horario?</b></div>
<div style="position:absolute;left:90px;right:90px;top:560px;background:var(--petroleo);color:var(--bv);border-radius:26px;padding:48px 52px">
  <div style="font-size:42px;line-height:1.32;font-weight:500">En Citara, los horarios los calcula el sistema con tu agenda, <span style="color:var(--naranja);font-weight:600">no la IA.</span></div>
  <div style="font-size:34px;line-height:1.38;margin-top:28px;color:var(--salvia)">La IA entiende lo que escribe tu cliente y redacta la respuesta.</div>
</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(3)}</div>""")

# ---------- 5. Cuándo entra una persona ----------
page("05", head(LABEL) + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:80px">Cuándo entra <b>una persona.</b></div>
<div style="position:absolute;left:90px;right:90px;top:500px">
  <div style="display:flex;flex-wrap:wrap;gap:18px">
    <span style="background:#FDEBD8;border-radius:40px;padding:18px 30px;font-size:32px;font-weight:600">Una excepción de horario</span>
    <span style="background:#FDEBD8;border-radius:40px;padding:18px 30px;font-size:32px;font-weight:600">Una queja</span>
    <span style="background:#FDEBD8;border-radius:40px;padding:18px 30px;font-size:32px;font-weight:600">Una petición poco común</span>
  </div>
  <div class="body" style="margin-top:60px;font-size:42px;line-height:1.3">Pasan a tu equipo <b style="font-weight:600;color:var(--petroleo)">en la misma conversación.</b></div>
</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(4)}</div>""")

# ---------- 6. Seis pasos ----------
page("06", head(LABEL) + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:76px">Configúralo <b>en 6 pasos.</b></div>
<div style="position:absolute;left:90px;right:90px;top:400px">{rows([
    ("Servicios y duraciones", ""),
    ("Horarios reales", ""),
    ("Qué resuelve el agente", ""),
    ("Reglas de cancelación", ""),
    ("Prueba con casos reales", ""),
    ("Revisa la agenda a diario", ""),
], size="t")}</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(5)}</div>""")

# ---------- 7. Cierre ----------
page("07", f"""
<div style="position:absolute;left:90px;right:90px;top:300px">
  <div class="eyebrow">Guía</div>
  <div class="h1" style="font-size:70px;margin-top:34px">Lee la guía<br>completa en<br><b>citara.com.co/guias</b></div>
  <div style="margin-top:64px;display:flex;align-items:center;gap:34px">
    <span class="pill">Prueba gratis 7 días <span style="font-size:34px">→</span></span>
  </div>
  <div class="body" style="margin-top:30px;color:var(--salvia)">Sin tarjeta.</div>
</div>
<img class="logo" src="{A}/citara-oscuro.svg" style="position:absolute;left:90px;bottom:96px;width:210px">
<div style="position:absolute;right:90px;bottom:106px">{dots(6, True)}</div>""", cls="dark")
print("ok")
