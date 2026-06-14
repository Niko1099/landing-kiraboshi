# Kiraboshi — Landing Page Comercial (SaaS para restaurantes)

Landing page comercial del sistema **SaaS Kiraboshi**, una plataforma en la nube que
digitaliza la operación de un restaurante: **menú digital, pedidos en línea, reservas de
mesa, cobro por QR y panel de reportes**. El objetivo de la página es **captar leads**
(solicitudes de prueba gratis) de dueños de restaurantes.

> Proyecto académico — **Programación Web II**, Universidad del Valle (Univalle).
> Autor: **Nicolas Colautti Rodriguez**.

---

## 🧭 Explicación del sitio

La landing está pensada con un recorrido persuasivo de arriba hacia abajo, donde cada
sección responde a una etapa de la decisión del cliente:

| # | Sección | Qué hace |
|---|---------|----------|
| 1 | **Hero** | Titular que define el problema ("tu restaurante sigue con comandas de papel"), subtítulo, CTA principal *"Inicia tu prueba gratis"* y un **mockup del panel** del sistema + foto de producto. |
| 2 | **Problema / Solución** | Dos columnas: los *puntos de dolor* de gestionar a mano vs. cómo Kiraboshi los resuelve. |
| 3 | **Características (Features)** | 4 funcionalidades clave: menú digital con QR, pedidos/comanda digital, reservas con aforo, reportes y pagos QR. |
| 4 | **Planes y Precios** | Tabla comparativa de 3 planes: **Esencial (Freemium)**, **Pro** (destacado) e **Imperial (Enterprise)**. |
| 5 | **Prueba Social** | Banda de métricas de éxito esperadas + 3 testimonios simulados con foto. |
| 6 | **Formulario de captura + Footer** | Formulario de registro con validación; pie con enlaces legales. |

Al enviar el formulario **no se conecta a ningún backend**: se valida en el cliente, se
previene la recarga, se limpian los campos y se muestra un **modal de agradecimiento**
con imagen.

### Identidad visual (no genérica)
Se evitó el estilo "genérico de IA". La estética se inspira en un **templo japonés**,
coherente con la marca Kiraboshi (綺羅星, *"estrella resplandeciente"*):

- **Paleta:** noche de tinta `#1d1418`, rojo laca `#c8372d`, oro de farol `#e2b13c`,
  papel washi `#f6eedd` y rosa sakura `#f4b8c8`.
- **Tipografías:** *Shippori Mincho* (títulos, con aire japonés) y *Noto Sans JP* (texto).
- **Fotografías reales** de comida y restaurantes en todas las secciones (no íconos planos).
- Mockup del panel dibujado a mano en **SVG** (no una plantilla genérica).

---

## 🛠️ Stack tecnológico

- **HTML5** semántico (`header`, `nav`, `main`, `section`, `article`, `figure`, `footer`).
- **CSS3** propio, **mobile-first**, con variables y *media queries* (640 px / 980 px).
- **JavaScript** puro (sin frameworks ni dependencias) para validación y modal.

No requiere build ni servidor de aplicaciones: son archivos estáticos.

## 📁 Estructura

```
landing-kiraboshi/
├── index.html              # Página única con las 6 secciones
├── css/
│   └── estilos.css         # Estilos responsive (mobile-first)
├── js/
│   └── main.js             # Validación del formulario + modal
├── img/                    # Fotografías (Pexels) + mockup SVG
│   ├── mockup-dashboard.svg
│   ├── hero-comida.jpg, feat-*.jpg, testi-*.jpg, ...
└── mapa-navegacion/        # Tarea 2: mapa del sitio (imprimible)
    ├── mapa-navegacion.png
    ├── mapa-navegacion.pdf
    └── gen_mapa.py
```

## ▶️ Cómo ejecutarlo

Por ser un sitio estático, basta **abrir `index.html`** en el navegador.
Para una vista idéntica a producción, servirlo por HTTP:

```bash
# Dentro de la carpeta landing-kiraboshi/
python -m http.server 8099
# Luego abrir: http://127.0.0.1:8099/
```

## ✅ Formulario (validación en el cliente)

- Campos obligatorios: **nombre, restaurante, correo y plan**.
- El correo se valida con expresión regular (`texto@texto.tld`).
- Si falta o es inválido un dato → mensaje de error bajo el campo.
- Si todo es válido → `preventDefault()`, se limpian los campos y aparece el
  **modal de agradecimiento** con imagen. **Nunca recarga la página.**

## 🗺️ Tarea 2 — Mapa de navegación

En `mapa-navegacion/` está el mapa del sitio del SaaS (con títulos, rutas y
descripciones de cada página, partiendo de la landing) en **PNG** y **PDF** listo
para imprimir.

---
© 2026 Kiraboshi 綺羅星 — Proyecto académico, Univalle.
