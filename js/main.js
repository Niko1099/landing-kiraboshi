/* ══════════════════════════════════════════════════════════════════
   KIRABOSHI — Landing comercial
   - Año dinámico en el footer
   - Cierre del menú móvil al navegar
   - Validación del formulario en el lado del cliente (sin backend)
   - Modal de agradecimiento
   ══════════════════════════════════════════════════════════════════ */
(function () {
    'use strict';

    document.addEventListener('DOMContentLoaded', function () {

        /* ---------- Año dinámico en el footer ---------- */
        var anio = document.getElementById('anio');
        if (anio) { anio.textContent = new Date().getFullYear(); }

        /* ---------- Cerrar el menú móvil al hacer clic en un enlace ---------- */
        var toggle = document.getElementById('menu-toggle');
        if (toggle) {
            document.querySelectorAll('.nav__links a').forEach(function (enlace) {
                enlace.addEventListener('click', function () { toggle.checked = false; });
            });
        }

        /* ════════════════ FORMULARIO + VALIDACIÓN ════════════════ */
        var form = document.getElementById('form-registro');
        var modal = document.getElementById('modal-gracias');

        // Regla de email: texto@texto.tld (mínimo 2 letras en el dominio)
        var RE_EMAIL = /^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,}$/;

        // Bloquea la validación en vivo durante el envío exitoso (al limpiar el
        // formulario y abrir el modal) para que un blur no reabra falsos errores.
        var bloquearEnVivo = false;

        // Define los campos a validar y sus mensajes
        var REGLAS = {
            nombre:      { vacio: 'Ingresá tu nombre y apellido.' },
            restaurante: { vacio: 'Ingresá el nombre del restaurante.' },
            email:       { vacio: 'Ingresá tu correo electrónico.', formato: 'Ingresá un correo válido (ej. hola@dominio.com).' },
            plan:        { vacio: 'Elegí un plan de interés.' }
        };

        function mostrarError(campo, mensaje) {
            var contenedor = campo.closest('.campo');
            var aviso = contenedor.querySelector('.error');
            contenedor.classList.add('campo--error');
            campo.setAttribute('aria-invalid', 'true');
            if (aviso) { aviso.textContent = mensaje; }
        }

        function limpiarError(campo) {
            var contenedor = campo.closest('.campo');
            var aviso = contenedor.querySelector('.error');
            contenedor.classList.remove('campo--error');
            campo.removeAttribute('aria-invalid');
            if (aviso) { aviso.textContent = ''; }
        }

        function validarCampo(campo) {
            var regla = REGLAS[campo.name];
            if (!regla) { return true; }
            var valor = (campo.value || '').trim();

            if (valor === '') {
                mostrarError(campo, regla.vacio);
                return false;
            }
            if (campo.name === 'email' && !RE_EMAIL.test(valor)) {
                mostrarError(campo, regla.formato);
                return false;
            }
            limpiarError(campo);
            return true;
        }

        if (form) {
            // Validación en vivo: limpia el error en cuanto el usuario corrige
            Object.keys(REGLAS).forEach(function (nombre) {
                var campo = form.elements[nombre];
                if (!campo) { return; }
                campo.addEventListener('input', function () {
                    if (bloquearEnVivo) { return; }
                    if (campo.closest('.campo').classList.contains('campo--error')) {
                        validarCampo(campo);
                    }
                });
                campo.addEventListener('blur', function () {
                    if (bloquearEnVivo) { return; }
                    validarCampo(campo);
                });
            });

            form.addEventListener('submit', function (evento) {
                evento.preventDefault(); // No recargar la página ni conectar a backend

                var valido = true;
                var primerError = null;

                Object.keys(REGLAS).forEach(function (nombre) {
                    var campo = form.elements[nombre];
                    if (!campo) { return; }
                    if (!validarCampo(campo)) {
                        valido = false;
                        if (!primerError) { primerError = campo; }
                    }
                });

                if (!valido) {
                    if (primerError) { primerError.focus(); }
                    return;
                }

                // Éxito simulado: limpiar campos y mostrar el modal de agradecimiento.
                // bloquearEnVivo evita que el cambio de foco al abrir el modal
                // dispare un blur que revalide los campos ya vacíos.
                bloquearEnVivo = true;
                form.reset();
                Object.keys(REGLAS).forEach(function (nombre) {
                    var campo = form.elements[nombre];
                    if (campo) { limpiarError(campo); }
                });
                abrirModal();
                bloquearEnVivo = false;
            });
        }

        /* ════════════════ MODAL ════════════════ */
        var ultimoFoco = null;

        function abrirModal() {
            if (!modal) { return; }
            ultimoFoco = document.activeElement;
            modal.hidden = false;
            document.body.classList.add('modal-abierto');
            var btn = modal.querySelector('.btn');
            if (btn) { btn.focus(); }
        }

        function cerrarModal() {
            if (!modal) { return; }
            modal.hidden = true;
            document.body.classList.remove('modal-abierto');
            if (ultimoFoco) { ultimoFoco.focus(); }
        }

        if (modal) {
            modal.querySelectorAll('[data-cerrar-modal]').forEach(function (el) {
                el.addEventListener('click', cerrarModal);
            });
            document.addEventListener('keydown', function (e) {
                if (e.key === 'Escape' && !modal.hidden) { cerrarModal(); }
            });
        }
    });
})();
