/* =========================================================
   EcoVerde RD · JavaScript del sitio
   ========================================================= */

const CONSEJOS = [
    'Lleva una bolsa reutilizable cuando vayas al colmado o al supermercado.',
    'Cierra la llave mientras te enjabonas: puedes ahorrar hasta 20 litros de agua por ducha.',
    'Desconecta el cargador cuando no lo uses; sigue consumiendo energía.',
    'Separa los residuos orgánicos y úsalos como abono para tus plantas.',
    'En la playa, recoge tu basura y, si puedes, la que encuentres cerca.',
    'Prefiere productos locales: recorren menos distancia y contaminan menos.',
    'Planta un árbol nativo, como la caoba o el roble criollo.',
];

/* ---------- Alertas personalizadas (Bootstrap) ---------- */
function mostrarAlerta(mensaje, tipo = 'success') {
    const zona = document.getElementById('zonaAlertas');
    if (!zona) return;
    const alerta = document.createElement('div');
    alerta.className = `alert alert-${tipo} alert-dismissible fade show shadow`;
    alerta.setAttribute('role', 'alert');
    alerta.innerHTML = `${mensaje}<button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Cerrar"></button>`;
    zona.appendChild(alerta);
    setTimeout(() => bootstrap.Alert.getOrCreateInstance(alerta).close(), 4500);
}

/* ---------- Modal del consejo ecológico ---------- */
function consejoAleatorio() {
    return CONSEJOS[Math.floor(Math.random() * CONSEJOS.length)];
}

function abrirModalConsejo() {
    document.getElementById('textoConsejo').textContent = consejoAleatorio();
    bootstrap.Modal.getOrCreateInstance(document.getElementById('modalConsejo')).show();
}

document.addEventListener('DOMContentLoaded', () => {
    // Año actual en el footer
    const anio = document.getElementById('anioActual');
    if (anio) anio.textContent = new Date().getFullYear();

    // Botones del consejo (inicio) y "otro consejo" dentro del modal
    document.getElementById('btnConsejo')?.addEventListener('click', abrirModalConsejo);
    document.getElementById('otroConsejo')?.addEventListener('click', () => {
        document.getElementById('textoConsejo').textContent = consejoAleatorio();
    });

    // Alerta nativa de JavaScript + alerta Bootstrap
    document.getElementById('btnCompromiso')?.addEventListener('click', () => {
        alert('¡Gracias por comprometerte con el medio ambiente! 🌱');
        mostrarAlerta('<i class="bi bi-check-circle"></i> Tu compromiso quedó registrado. ¡Cada acción cuenta!');
    });

    // Contadores animados en la página de inicio
    const contadores = document.querySelectorAll('[data-contador]');
    const animar = (el) => {
        const meta = parseInt(el.dataset.contador, 10);
        const sufijo = el.dataset.sufijo || '';
        let actual = 0;
        const paso = Math.max(1, Math.ceil(meta / 40));
        const intervalo = setInterval(() => {
            actual = Math.min(meta, actual + paso);
            el.textContent = actual + sufijo;
            if (actual >= meta) clearInterval(intervalo);
        }, 30);
    };
    if ('IntersectionObserver' in window) {
        const obs = new IntersectionObserver((entradas) => {
            entradas.forEach((e) => {
                if (e.isIntersecting) { animar(e.target); obs.unobserve(e.target); }
            });
        });
        contadores.forEach((c) => obs.observe(c));
    } else {
        contadores.forEach(animar);
    }

    // Botones "Leer más" que cambian su texto al pasar el mouse
    document.querySelectorAll('[data-texto-hover]').forEach((btn) => {
        const original = btn.textContent;
        btn.addEventListener('mouseenter', () => { btn.textContent = btn.dataset.textoHover; });
        btn.addEventListener('mouseleave', () => { btn.textContent = original; });
    });

    // Botón volver arriba
    const btnArriba = document.getElementById('btnArriba');
    window.addEventListener('scroll', () => {
        btnArriba.classList.toggle('visible', window.scrollY > 400);
    });
    btnArriba.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));

    // Formulario de contacto: validación en el navegador antes de enviar
    const formContacto = document.getElementById('formContacto');
    formContacto?.addEventListener('submit', (e) => {
        const campos = formContacto.querySelectorAll('input.form-control, textarea');
        let valido = true;
        campos.forEach((c) => {
            const vacio = !c.value.trim();
            const correoMalo = c.type === 'email' && c.value && !/^\S+@\S+\.\S+$/.test(c.value);
            c.classList.toggle('is-invalid', vacio || correoMalo);
            if (vacio || correoMalo) valido = false;
        });
        if (!valido) {
            e.preventDefault();
            mostrarAlerta('<i class="bi bi-exclamation-triangle"></i> Completa todos los campos con datos válidos.', 'danger');
            return;
        }
        if (!document.getElementById('aceptoPrivacidad').checked) {
            e.preventDefault();
            mostrarAlerta('Debes aceptar la política de privacidad para enviar el mensaje.', 'warning');
        }
    });

    // Login: mostrar u ocultar la contraseña
    const verPassword = document.getElementById('verPassword');
    verPassword?.addEventListener('click', () => {
        const input = document.getElementById('id_password');
        const oculto = input.type === 'password';
        input.type = oculto ? 'text' : 'password';
        verPassword.innerHTML = oculto ? '<i class="bi bi-eye-slash"></i>' : '<i class="bi bi-eye"></i>';
    });

    // Especies: buscador en vivo
    const buscador = document.getElementById('buscarEspecie');
    buscador?.addEventListener('input', () => {
        const texto = buscador.value.trim().toLowerCase();
        let visibles = 0;
        document.querySelectorAll('.especie-item').forEach((item) => {
            const coincide = item.dataset.busqueda.includes(texto);
            item.classList.toggle('d-none', !coincide);
            if (coincide) visibles++;
        });
        document.getElementById('sinResultados').classList.toggle('d-none', visibles > 0);
    });

    // Especies: llenar el modal con los datos de la tarjeta
    const modalEspecie = document.getElementById('modalEspecie');
    modalEspecie?.addEventListener('show.bs.modal', (e) => {
        const d = e.relatedTarget.dataset;
        document.getElementById('modalEspecieTitulo').textContent = d.nombre;
        document.getElementById('modalEspecieCientifico').textContent = d.cientifico;
        document.getElementById('modalEspecieEstado').textContent = d.estado;
        document.getElementById('modalEspecieDescripcion').textContent = d.descripcion;
        const img = document.getElementById('modalEspecieImagen');
        img.src = d.imagen;
        img.alt = d.nombre;
    });

    // Calculadora de botellas plásticas
    document.getElementById('btnCalcular')?.addEventListener('click', () => {
        const valor = parseInt(document.getElementById('botellasSemana').value, 10);
        const resultado = document.getElementById('resultadoCalculo');
        if (isNaN(valor) || valor < 0) {
            mostrarAlerta('Escribe un número válido de botellas.', 'warning');
            resultado.textContent = '';
            return;
        }
        resultado.textContent = `Evitarías unas ${valor * 52} botellas plásticas al año. ¡Excelente!`;
    });

    // Compartir artículo (copia el enlace)
    document.getElementById('btnCompartir')?.addEventListener('click', async () => {
        try {
            await navigator.clipboard.writeText(window.location.href);
            mostrarAlerta('<i class="bi bi-link-45deg"></i> Enlace copiado. ¡Compártelo con tus amigos!', 'info');
        } catch {
            alert('Copia este enlace: ' + window.location.href);
        }
    });
});
