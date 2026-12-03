"""Semana 3 · La coexistencia (M19).

Carrusel "Conectas tu WhatsApp en unos minutos" y post "Tu equipo tiene la última palabra".
Fuentes del texto:
- FAQ del sitio (citara-web/app/page.tsx): "Sigue siendo tuyo y sigue en tu WhatsApp Business. Lo conectas tú
  desde el panel, en unos minutos, y lo sigues usando en tu teléfono. Si contestas desde la app, Citara no se
  mete en esa conversación."
- /prueba (citara-web/app/prueba/page.tsx): "Los 7 días empiezan el día que lo conectas." y "Prefiero que me ayuden".
- Pasos y requisitos: citara/docs/ALTA-DE-CLIENTE.md §1.4 ("Conectar mi WhatsApp", cuenta de Meta, número de la
  app de WhatsApp Business, código QR; app actualizada; apagar bienvenida y ausencia; se cierran WhatsApp Web y
  los otros dispositivos vinculados). El cierre de WhatsApp Web no se muestra en público (decisión de Andrés, 3 dic 2026).
"""
from pathlib import Path

ROOT = Path(__file__).parent / "src"
A = "../../assets"
N = 7
HEAD = """<!doctype html><html><head><meta charset="utf-8"><meta name="size" content="1080x1350">
<link rel="stylesheet" href="../base.css"><style>:root{{--w:1080px;--h:1350px}}
.card{{background:#fff;border-radius:28px;box-shadow:0 24px 70px rgba(46,64,82,.14);border:1px solid rgba(46,64,82,.07);overflow:hidden;color:var(--pizarra)}}
.card-h{{padding:24px 30px;background:#F6FAF8;border-bottom:1px solid rgba(46,64,82,.08);display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:27px}}
.row{{display:flex;gap:24px;align-items:flex-start;padding:26px 0;border-top:1px solid rgba(46,64,82,.12)}}
.ok{{flex:none;width:58px;height:58px;border-radius:50%;background:var(--salvia-2);display:grid;place-items:center}}
.btn{{display:inline-block;background:var(--petroleo);color:var(--bv);font-weight:600;font-size:30px;padding:22px 36px;border-radius:16px}}
.field{{border:2px solid rgba(46,64,82,.18);border-radius:14px;padding:20px 24px;font-size:30px}}
</style></head><body><div class="canvas {cls}">{body}</div></body></html>"""
CHECK = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0C7489" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'


def page(folder, name, body, cls=""):
    d = ROOT / folder; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}.html").write_text(HEAD.format(body=body, cls=cls), encoding="utf-8")


def dots(i, dark=False):
    on = "var(--naranja)" if dark else "var(--petroleo)"
    off = "rgba(251,254,249,.3)" if dark else "rgba(46,64,82,.18)"
    return "".join(f'<span style="display:inline-block;height:10px;border-radius:5px;margin-left:10px;width:{40 if k == i else 10}px;background:{on if k == i else off}"></span>' for k in range(N))


def head(label):
    return f"""<div style="position:absolute;left:90px;right:90px;top:92px;display:flex;justify-content:space-between;align-items:center">
  <div class="eyebrow">{label}</div><img src="{A}/citara-simbolo-claro.svg" style="width:78px"></div>"""


NOTE = '<div class="note" style="position:absolute;left:90px;bottom:100px">Vista ilustrativa · datos de ejemplo</div>'

# ---------- 1. Portada ----------
page("w3-carrusel", "01", f"""
<img class="logo" src="{A}/citara-oscuro.svg" style="position:absolute;left:90px;top:96px;width:250px">
<div style="position:absolute;left:90px;right:90px;top:330px">
  <div class="eyebrow">Tu número no cambia</div>
  <div class="h1" style="font-size:92px;margin-top:34px">Conectas tu WhatsApp <b>en unos minutos.</b></div>
  <div class="body" style="margin-top:44px;color:var(--salvia);max-width:860px">Y lo sigues usando en tu teléfono, como siempre. Así se hace.</div>
</div>
<div style="position:absolute;left:90px;bottom:96px;font-weight:600;font-size:28px;color:var(--naranja)">Desliza →</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(0, True)}</div>""", cls="dark")

# ---------- 2. Antes de empezar ----------
req = "".join(f'<div class="row"{" style=\"border-bottom:1px solid rgba(46,64,82,.12)\"" if k == 2 else ""}><div class="ok">{CHECK}</div><div><div style="font-family:Unbounded;font-weight:600;font-size:38px;letter-spacing:-.02em;line-height:1.15">{t}</div><div style="font-size:30px;line-height:1.36;opacity:.75;margin-top:8px">{d}</div></div></div>'
              for k, (t, d) in enumerate([
                  ("Tu número en WhatsApp Business.", "La app, en tu teléfono y actualizada."),
                  ("Tu cuenta de Meta a la mano.", "La misma con la que entras a Facebook."),
                  ("Bienvenida y ausencia, apagadas.", "Los mensajes automáticos de la app, en Herramientas."),
              ]))
page("w3-carrusel", "02", head("Antes de empezar") + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:76px">Ten esto <b>listo.</b></div>
<div style="position:absolute;left:90px;right:90px;top:400px">{req}</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(1)}</div>""")

# ---------- 3–5. Pasos ----------
STEPS = [
    ("Pulsa “Conectar mi WhatsApp”.", "Al final de la guía del panel, cuando ya configuraste tus servicios, tu equipo y tus horarios.",
     f"""<div class="card"><div class="card-h"><img src="{A}/citara-claro.svg" style="width:150px"><span style="font-size:24px;opacity:.6">Guía · último paso</span></div>
        <div style="padding:40px 34px 44px"><div style="font-size:34px;font-weight:600">Tu WhatsApp</div>
        <div style="font-size:27px;opacity:.7;margin:10px 0 30px">Conecta el número de tu negocio.</div><span class="btn">Conectar mi WhatsApp</span></div></div>"""),
    ("Entra con tu cuenta de Meta.", "Y escribe el número de tu app de WhatsApp Business.",
     """<div class="card"><div class="card-h"><span>Cuenta de Meta</span><span class="chip" style="font-size:22px;background:var(--salvia-2);color:var(--petroleo);padding:8px 18px;border-radius:30px">Paso 2 de 3</span></div>
        <div style="padding:36px 34px 44px;display:flex;flex-direction:column;gap:22px">
          <div style="font-size:24px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;opacity:.55">Número de WhatsApp Business</div>
          <div class="field">+57 300 000 0000</div>
          <div style="align-self:flex-start" class="btn">Siguiente</div></div></div>"""),
    ("Escanea el código QR.", "Con la app de WhatsApp Business de tu teléfono. Y listo.",
     """<div class="card" style="display:flex;align-items:center;gap:40px;padding:40px 44px">
        <svg width="300" height="300" viewBox="0 0 30 30" style="flex:none"><rect width="30" height="30" rx="2" fill="#fff"/>
          <g fill="#2E4052"><rect x="2" y="2" width="8" height="8" rx="1.5"/><rect x="20" y="2" width="8" height="8" rx="1.5"/><rect x="2" y="20" width="8" height="8" rx="1.5"/></g>
          <g fill="#fff"><rect x="3.5" y="3.5" width="5" height="5" rx="1"/><rect x="21.5" y="3.5" width="5" height="5" rx="1"/><rect x="3.5" y="21.5" width="5" height="5" rx="1"/></g>
          <g fill="#2E4052"><rect x="5" y="5" width="2" height="2"/><rect x="23" y="5" width="2" height="2"/><rect x="5" y="23" width="2" height="2"/>
          <rect x="12" y="3" width="2" height="2"/><rect x="15" y="5" width="2" height="2"/><rect x="12" y="8" width="3" height="2"/><rect x="17" y="12" width="2" height="3"/>
          <rect x="12" y="13" width="3" height="2"/><rect x="3" y="12" width="2" height="2"/><rect x="7" y="14" width="3" height="2"/><rect x="21" y="13" width="2" height="2"/>
          <rect x="25" y="16" width="2" height="3"/><rect x="13" y="17" width="2" height="2"/><rect x="20" y="20" width="3" height="2"/><rect x="24" y="22" width="2" height="2"/>
          <rect x="13" y="22" width="2" height="3"/><rect x="17" y="24" width="3" height="2"/><rect x="22" y="25" width="3" height="2"/><rect x="16" y="18" width="2" height="2"/></g>
          <g transform="translate(11.5 11.5) scale(.026)"><path fill="#F9912C" d="M161.26,0H0c7.9,8.65,29.35,38.79,29.35,38.79v68.21h0c0,59.09,47.91,107,107,107h24.91c59.09,0,107-47.91,107-107h0C268.26,47.91,220.35,0,161.26,0Z"/></g></svg>
        <div style="font-size:30px;line-height:1.4;opacity:.8">En tu teléfono: abre la app y escanea el código que aparece en el panel.</div></div>"""),
]
for i, (title, sub, mock) in enumerate(STEPS, start=1):
    page("w3-carrusel", f"{i + 2:02d}", head(f"Paso {i} de 3") + f"""
<div style="position:absolute;left:90px;right:90px;top:180px;bottom:170px;display:flex;flex-direction:column;justify-content:flex-start;gap:110px">
  <div><div class="h1" style="font-size:72px">{title}</div><div style="font-size:36px;line-height:1.38;opacity:.8;margin-top:24px">{sub}</div></div>
  <div style="zoom:1.12">{mock}</div>
</div>
{NOTE}<div style="position:absolute;right:90px;bottom:106px">{dots(i + 1)}</div>""")

# ---------- 6. Listo ----------
done = "".join(f'<div class="row"{" style=\"border-bottom:1px solid rgba(46,64,82,.12)\"" if k == 2 else ""}><div class="ok">{CHECK}</div><div style="font-size:34px;line-height:1.36;padding-top:6px">{t}</div></div>'
               for k, t in enumerate([
                   "Citara contesta las citas en tu número.",
                   "Tú sigues escribiendo desde tu teléfono, cuando quieras.",
                   "Si contestas desde la app, <b style=\"font-weight:600;color:var(--petroleo)\">Citara no se mete en esa conversación.</b>",
               ]))
page("w3-carrusel", "06", head("Listo") + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:76px">Tu número sigue <b>en tu app.</b></div>
<div style="position:absolute;left:90px;right:90px;top:420px">{done}</div>
<div style="position:absolute;left:90px;right:90px;top:900px;background:var(--salvia-3);border-left:8px solid var(--naranja);border-radius:0 18px 18px 0;padding:24px 30px;font-size:28px;line-height:1.38">
  <b style="font-weight:600">Y tu prueba arranca:</b> los 7 días gratis empiezan el día que lo conectas.</div>
<div style="position:absolute;right:90px;bottom:106px">{dots(5)}</div>""")

# ---------- 7. Cierre ----------
page("w3-carrusel", "07", f"""
<div style="position:absolute;left:90px;right:90px;top:280px">
  <div class="eyebrow">Pruébalo en tu propio número</div>
  <div class="h1" style="font-size:70px;margin-top:34px">Tu número no cambia.<br>Tu WhatsApp <b>tampoco.</b></div>
  <div class="body" style="margin-top:44px;color:var(--salvia);max-width:860px">Prueba Citara 7 días gratis, sin tarjeta. ¿Prefieres hacerlo con ayuda? Hacemos el alta contigo.</div>
  <div style="margin-top:56px;display:flex;align-items:center;gap:34px">
    <span class="pill">Prueba gratis 7 días <span style="font-size:34px">→</span></span>
    <span class="url" style="color:var(--bv)">citara.com.co</span>
  </div>
</div>
<img class="logo" src="{A}/citara-oscuro.svg" style="position:absolute;left:90px;bottom:96px;width:210px">
<div style="position:absolute;right:90px;bottom:106px">{dots(6, True)}</div>""", cls="dark")

# ---------- Post: Tu equipo tiene la última palabra ----------
def col(title, items, accent, bg):
    li = "".join(f'<div style="font-size:31px;line-height:1.3;padding:16px 0;border-top:1px solid rgba(46,64,82,.12)">{t}</div>' for t in items)
    return f"""<div style="flex:1;background:{bg};border-radius:24px;padding:30px 30px 18px">
      <div style="font-weight:700;font-size:23px;letter-spacing:.12em;text-transform:uppercase;color:{accent};margin-bottom:12px">{title}</div>{li}</div>"""

page("w3-post", "ultima-palabra", head("Tú decides cuándo entrar") + f"""
<div class="h1" style="position:absolute;left:90px;right:90px;top:180px;font-size:80px">Tu equipo tiene <b>la última palabra.</b></div>
<div style="position:absolute;left:90px;right:90px;top:470px;display:flex;gap:24px">
  {col("Citara se encarga", ["Preguntar horarios", "Agendar", "Confirmar", "Reprogramar y cancelar"], "var(--petroleo)", "var(--salvia-3)")}
  {col("Tu equipo decide", ["Lo que necesita criterio", "Los casos especiales", "Escribir cuando quiera", "Desde su teléfono"], "#B35F0A", "#FDEBD8")}
</div>
<div style="position:absolute;left:90px;right:90px;top:1000px;background:var(--petroleo);color:var(--bv);border-radius:22px;padding:28px 32px;display:flex;gap:22px;align-items:center">
  <svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#F9912C" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>
  <div style="font-size:31px;line-height:1.34;font-weight:500">Si contestas desde la app, Citara no se mete en esa conversación.</div>
</div>
<div style="position:absolute;left:90px;right:90px;bottom:88px;display:flex;justify-content:space-between;align-items:center">
  <img src="{A}/citara-claro.svg" style="width:190px"><span class="url" style="font-size:26px;color:var(--petroleo)">citara.com.co</span>
</div>""")
print("ok")
