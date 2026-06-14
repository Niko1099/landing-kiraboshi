# -*- coding: utf-8 -*-
"""Mapa de navegacion (Site Map) del SaaS Kiraboshi, iniciando desde el landing.
Cada nodo es una 'pagina' con wireframe + titulo + ruta + descripcion.
Genera PNG (vista) y PDF A3 horizontal (para imprimir)."""
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import matplotlib.patches as mpatches
from matplotlib.path import Path

# ---------- paleta ----------
CARBON   = '#1d1418'
LACA     = '#c8372d'
LACA_OSC = '#8f231c'
ORO      = '#b9892b'
ORO_CLA  = '#e2b13c'
WASHI    = '#f6eedd'
TINTA    = '#120c0e'
GRIS_TXT = '#3a2a22'
GRIS_DESC= '#5c4a3e'
WIRE     = '#d9c9ad'
LINEA    = '#9c8a76'

fig, ax = plt.subplots(figsize=(22.5, 13))
ax.set_xlim(-2, 154)
ax.set_ylim(0, 100)
ax.axis('off')
fig.patch.set_facecolor('white')
ax.set_facecolor('white')

def card(cx, cy, w, h, titulo, ruta, desc, header=LACA, header_txt='white',
         titulo_fs=11, ruta_fs=8, desc_fs=8.5, desc_wrap=26):
    """Dibuja una 'pagina' tipo wireframe y devuelve (top, bottom) anchors."""
    x0, y0 = cx - w/2, cy - h/2
    # cuerpo de la pagina
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0.0,rounding_size=0.8',
                                facecolor='white', edgecolor='#b9a98e', lw=1.3, zorder=5))
    # franja de cabecera coloreada con el titulo
    hh = h * 0.34
    ax.add_patch(FancyBboxPatch((x0, y0 + h - hh), w, hh,
                                boxstyle='round,pad=0.0,rounding_size=0.8',
                                facecolor=header, edgecolor='none', zorder=5.1))
    ax.add_patch(Rectangle((x0, y0 + h - hh), w, hh*0.5, facecolor=header, edgecolor='none', zorder=5.1))
    ax.text(cx, y0 + h - hh/2, titulo, ha='center', va='center', fontsize=titulo_fs,
            color=header_txt, fontweight='bold', zorder=6)
    # wireframe (lineas y bloques falsos)
    wy = y0 + h - hh - 1.0
    ax.add_patch(Rectangle((x0 + w*0.10, wy - 0.6), w*0.34, 1.3, facecolor=WIRE, edgecolor='none', zorder=5.4))
    for i in range(2):
        ax.add_patch(Rectangle((x0 + w*0.10, wy - 2.6 - i*1.4), w*0.80, 0.7,
                               facecolor='#ece0c8', edgecolor='none', zorder=5.4))
    # ruta (monospace)
    ax.text(cx, y0 + 1.1, ruta, ha='center', va='center', fontsize=ruta_fs,
            family='monospace', color=LACA_OSC, zorder=6)
    # descripcion (debajo de la tarjeta)
    desc_t = '\n'.join(textwrap.wrap(desc, desc_wrap))
    ax.text(cx, y0 - 1.4, desc_t, ha='center', va='top', fontsize=desc_fs,
            color=GRIS_DESC, zorder=6, linespacing=1.25)
    return (cx, y0 + h), (cx, y0)  # top, bottom

def conecta(parent_bottom, child_top, color=LINEA, lw=1.6):
    """Conector en codo simple parent->child."""
    (px, py), (cx, cy) = parent_bottom, child_top
    midy = (py + cy) / 2
    verts = [(px, py), (px, midy), (cx, midy), (cx, cy)]
    codes = [Path.MOVETO, Path.LINETO, Path.LINETO, Path.LINETO]
    ax.add_patch(mpatches.PathPatch(Path(verts, codes), facecolor='none',
                                    edgecolor=color, lw=lw, zorder=3))

def bus(parent_bottom, hijos_top, color=LINEA, lw=1.6, bus_dy=None):
    """Conecta un padre con varios hijos mediante un bus horizontal."""
    px, py = parent_bottom
    tops = list(hijos_top)
    ys = [t[1] for t in tops]
    busy = bus_dy if bus_dy is not None else (py + max(ys)) / 2
    ax.plot([px, px], [py, busy], color=color, lw=lw, zorder=3, solid_capstyle='round')
    xs = [t[0] for t in tops]
    ax.plot([min(xs), max(xs)], [busy, busy], color=color, lw=lw, zorder=3, solid_capstyle='round')
    for (cx, cy) in tops:
        ax.plot([cx, cx], [busy, cy], color=color, lw=lw, zorder=3, solid_capstyle='round')

# ════════ NIVEL 0: LANDING ════════
land_t, land_b = card(78.5, 90, 24, 9, 'Landing Page', '/',
    'Página comercial de captura de leads: hero, problema/solución, funciones, precios, opiniones y registro.',
    header=CARBON, titulo_fs=14, desc_wrap=42)

# ════════ NIVEL 1: ZONAS ════════
pub_t, pub_b = card(39, 75, 22, 8.5, 'Zona Pública', '(sin login)',
    'Accesible para cualquier visitante, también por QR en la mesa.',
    header=LACA, desc_wrap=34)
pan_t, pan_b = card(118, 75, 22, 8.5, 'Panel de Administración', '/panel',
    'Backend del restaurante. Requiere iniciar sesión.',
    header=ORO, header_txt=TINTA, titulo_fs=10, desc_wrap=34)

bus(land_b, [pub_t, pan_t], bus_dy=83)

# ════════ NIVEL 2: PUBLICO ════════
reg_t, reg_b = card(12, 59, 15, 8.5, 'Registro / Prueba', '#registro',
    'Formulario validado. Al enviar muestra un modal de agradecimiento.',
    header=LACA, desc_wrap=22)
log_t, log_b = card(30, 59, 15, 8.5, 'Iniciar sesión', '/login',
    'Acceso de clientes y personal; recuperar contraseña.',
    header=LACA, desc_wrap=22)
men_t, men_b = card(48, 59, 15, 8.5, 'Menú digital', '/menu',
    'Carta por categorías con fotos y precios.',
    header=LACA, desc_wrap=22)
res_t, res_b = card(66, 59, 15, 8.5, 'Reservar mesa', '/reservar',
    'Fecha, hora y N° de personas con control de aforo.',
    header=LACA, desc_wrap=22)

bus(pub_b, [reg_t, log_t, men_t, res_t], bus_dy=67.5)

# ════════ NIVEL 2: PANEL (fila de 6) ════════
dash_t, dash_b = card(88, 59, 12, 8.5, 'Dashboard', '/panel',
    'KPIs del día: ventas, pedidos y reservas.', header=ORO, header_txt=TINTA, titulo_fs=9.5, desc_wrap=19)
gme_t, gme_b   = card(100, 59, 12, 8.5, 'Gestión de Menú', '/panel/menu',
    'ABM de platos y categorías (crear / editar).', header=ORO, header_txt=TINTA, titulo_fs=9, desc_wrap=19)
ped_t, ped_b   = card(112, 59, 12, 8.5, 'Pedidos', '/panel/pedidos',
    'Lista y detalle; cambio de estado.', header=ORO, header_txt=TINTA, titulo_fs=9.5, desc_wrap=19)
rea_t, rea_b   = card(124, 59, 12, 8.5, 'Reservas', '/panel/reservas',
    'Agenda del día y gestión de reservas.', header=ORO, header_txt=TINTA, titulo_fs=9.5, desc_wrap=19)
cli_t, cli_b   = card(136, 59, 12, 8.5, 'Clientes', '/panel/clientes',
    'Fichas e historial de pedidos.', header=ORO, header_txt=TINTA, titulo_fs=9.5, desc_wrap=19)
rep_t, rep_b   = card(148, 59, 12, 8.5, 'Reportes', '/panel/reportes',
    'Ventas por período; exportar PDF / Excel.', header=ORO, header_txt=TINTA, titulo_fs=9.5, desc_wrap=19)

bus(pan_b, [dash_t, gme_t, ped_t, rea_t, cli_t, rep_t], bus_dy=67.5)

# ════════ NIVEL 3+: SUB-PAGINAS PUBLICAS ════════
# Registro -> Modal
mod_t, mod_b = card(12, 43, 15, 8, 'Modal: ¡Gracias!', '(modal)',
    'Confirmación de la solicitud de prueba.', header=LACA_OSC, desc_wrap=22)
conecta(reg_b, mod_t)

# Menu -> Carrito -> Pago QR -> Confirmacion (cadena)
car_t, car_b = card(48, 43, 15, 8, 'Carrito', '/carrito',
    'Platos elegidos, cantidades y subtotal.', header=LACA_OSC, desc_wrap=22)
conecta(men_b, car_t)
qr_t, qr_b = card(48, 27, 15, 8, 'Pago con QR', '/checkout',
    'Cobro por código QR, sin manejar efectivo.', header=LACA_OSC, desc_wrap=22)
conecta(car_b, qr_t)
cnf_t, cnf_b = card(48, 11, 15, 8, 'Confirmación', '/pedido/exito',
    'N° de pedido y estado del pedido en vivo.', header=LACA_OSC, desc_wrap=22)
conecta(qr_b, cnf_t)

# Reservar -> Confirmacion reserva
crv_t, crv_b = card(66, 43, 15, 8, 'Reserva confirmada', '/reserva/exito',
    'Detalle y confirmación de la reserva.', header=LACA_OSC, titulo_fs=10, desc_wrap=22)
conecta(res_b, crv_t)

# ---------- leyenda ----------
lx, ly = 100, 30
ax.text(lx, ly + 6, 'Referencias', fontsize=12, fontweight='bold', color=GRIS_TXT)
leyenda = [(CARBON, 'Punto de entrada (landing)'),
           (LACA, 'Zona / página pública'),
           (LACA_OSC, 'Sub-página (flujo de compra/reserva)'),
           (ORO, 'Módulo del panel de administración')]
for i, (col, txt) in enumerate(leyenda):
    yy = ly + 2 - i*3.0
    ax.add_patch(FancyBboxPatch((lx, yy), 3.4, 1.8, boxstyle='round,pad=0,rounding_size=0.4',
                                facecolor=col, edgecolor='none', zorder=6))
    ax.text(lx + 4.4, yy + 0.9, txt, fontsize=10, va='center', color=GRIS_TXT, zorder=6)

# ---------- titulo ----------
ax.text(2, 98.5, 'MAPA DE NAVEGACIÓN — Kiraboshi (Sistema SaaS para restaurantes)',
        fontsize=19, fontweight='bold', color=CARBON, va='top')
ax.text(2, 95.4, 'Rutas del sitio iniciando desde la Landing Page · Programación Web II',
        fontsize=11, style='italic', color=GRIS_DESC, va='top')

# marco
ax.add_patch(Rectangle((-2, 0), 156, 100, facecolor='none', edgecolor='#cccccc', lw=1))

base = r'C:\Users\Nicolas\OneDrive\Escritorio\WEBAS\landing-kiraboshi\mapa-navegacion'
fig.savefig(base + r'\mapa-navegacion.png', dpi=170, bbox_inches='tight', facecolor='white')
fig.savefig(base + r'\mapa-navegacion.pdf', bbox_inches='tight', facecolor='white')
print('Mapa generado: PNG + PDF')
