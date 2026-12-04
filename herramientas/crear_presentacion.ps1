# Genera presentacion/EcoVerde_RD_Presentacion.pptx usando PowerPoint (COM).
# Uso:  powershell -ExecutionPolicy Bypass -File herramientas\crear_presentacion.ps1

$ErrorActionPreference = 'Stop'
$raiz = Split-Path -Parent $PSScriptRoot
$cap = Join-Path $raiz 'presentacion\capturas'
$salida = Join-Path $raiz 'presentacion\EcoVerde_RD_Presentacion.pptx'
$logo = Join-Path $raiz 'core\static\core\img\logo.svg'

# ---------- Paleta y fuentes ----------
$VERDE = '1F5F3A'; $VERDE2 = '2E7D4F'; $HOJA = '8BC34A'; $HOJA_OSC = '5E8F26'
$SOL = 'F4B942'; $SUAVE = 'EEF6EF'; $C_TEXTO = '1D2B22'; $GRIS = '5B6B60'; $BLANCO = 'FFFFFF'
$F_TITULO = 'Cambria'; $F_CUERPO = 'Calibri'
$W = 960; $H = 540

function C([string]$hex) {
    $r = [Convert]::ToInt32($hex.Substring(0, 2), 16)
    $g = [Convert]::ToInt32($hex.Substring(2, 2), 16)
    $b = [Convert]::ToInt32($hex.Substring(4, 2), 16)
    return $r + 256 * $g + 65536 * $b
}

function Caja($s, $x, $y, $w, $h, $color, [double]$radio = 0.08, [switch]$sombra, [int]$forma = 5) {
    $f = $s.Shapes.AddShape($forma, $x, $y, $w, $h)
    $f.Fill.ForeColor.RGB = (C $color)
    $f.Line.Visible = 0
    if ($forma -eq 5) { $f.Adjustments.Item(1) = $radio }
    if ($sombra) {
        $f.Shadow.Visible = -1; $f.Shadow.ForeColor.RGB = 0; $f.Shadow.Transparency = 0.85
        $f.Shadow.Blur = 14; $f.Shadow.OffsetX = 0; $f.Shadow.OffsetY = 4
    }
    $f.TextFrame.TextRange.Text = ''
    return $f
}

function Texto($s, $texto, $x, $y, $w, $h, [double]$tam = 16, $color = $C_TEXTO, [switch]$negrita,
               $fuente = $F_CUERPO, [int]$alinear = 1, [switch]$cursiva, [int]$ancla = 1, [switch]$vinetas, [double]$espacio = 0) {
    $t = $s.Shapes.AddTextbox(1, $x, $y, $w, $h)
    $tf = $t.TextFrame
    $tf.WordWrap = -1; $tf.AutoSize = 0
    $t.Top = [single]$y; $t.Height = [single]$h
    $tf.MarginLeft = 0; $tf.MarginRight = 0; $tf.MarginTop = 0; $tf.MarginBottom = 0
    $tf.VerticalAnchor = $ancla
    $r = $tf.TextRange
    $r.Text = $texto
    $r.Font.Name = $fuente; $r.Font.Size = $tam; $r.Font.Color.RGB = (C $color)
    $r.Font.Bold = [int][bool]$negrita; $r.Font.Italic = [int][bool]$cursiva
    $r.ParagraphFormat.Alignment = $alinear
    if ($espacio -gt 0) { $r.ParagraphFormat.SpaceAfter = $espacio }
    if ($vinetas) {
        $r.ParagraphFormat.Bullet.Visible = -1
        $r.ParagraphFormat.Bullet.Character = 8226
        $r.ParagraphFormat.Bullet.Font.Color.RGB = (C $HOJA_OSC)
        $r.IndentLevel = 1
        $t.TextFrame.Ruler.Levels.Item(1).FirstMargin = 0
        $t.TextFrame.Ruler.Levels.Item(1).LeftMargin = 18
    }
    return $t
}

function Circulo($s, $x, $y, $d, $etiqueta, $fondo = $VERDE2, $color = $BLANCO, [double]$tam = 0) {
    $c = $s.Shapes.AddShape(9, $x, $y, $d, $d)
    $c.Fill.ForeColor.RGB = (C $fondo); $c.Line.Visible = 0
    $tf = $c.TextFrame
    $tf.MarginLeft = 0; $tf.MarginRight = 0; $tf.MarginTop = 0; $tf.MarginBottom = 0
    $tf.WordWrap = 0
    $r = $tf.TextRange; $r.Text = $etiqueta
    if ($tam -eq 0) { $tam = [Math]::Round($d * 0.4) }
    $r.Font.Name = $F_CUERPO; $r.Font.Size = $tam; $r.Font.Bold = -1; $r.Font.Color.RGB = (C $color)
    $r.ParagraphFormat.Alignment = 2
    return $c
}

function Imagen($s, $ruta, $x, $y, $w, $h, [switch]$marco) {
    $p = $s.Shapes.AddPicture($ruta, 0, -1, $x, $y, $w, $h)
    if ($marco) {
        $p.Line.Visible = -1; $p.Line.ForeColor.RGB = (C 'D5E3D8'); $p.Line.Weight = 1
        $p.Shadow.Visible = -1; $p.Shadow.ForeColor.RGB = 0; $p.Shadow.Transparency = 0.8
        $p.Shadow.Blur = 18; $p.Shadow.OffsetX = 0; $p.Shadow.OffsetY = 6
    }
    return $p
}

function Fondo($s, $color) {
    $s.FollowMasterBackground = 0
    $s.Background.Fill.Solid()
    $s.Background.Fill.ForeColor.RGB = (C $color)
}

function Notas($s, $texto) {
    $s.NotesPage.Shapes.Placeholders.Item(2).TextFrame.TextRange.Text = $texto
}

$script:num = 0
function NuevaDiapositiva([string]$seccion, [string]$titulo, [switch]$oscura) {
    $script:num++
    $s = $pres.Slides.Add($script:num, 12)
    if ($oscura) { Fondo $s $VERDE } else {
        Fondo $s $BLANCO
        Texto $s $seccion 48 28 600 18 12 $HOJA_OSC -negrita | Out-Null
        $t = Texto $s $titulo 48 46 864 50 34 $VERDE -negrita -fuente $F_TITULO
        $t.Name = 'Titulo'
        Texto $s 'EcoVerde RD · Trabajo Final de Django' 48 508 400 16 10 $GRIS | Out-Null
        Texto $s "$script:num" 862 508 50 16 10 $GRIS -alinear 3 | Out-Null
    }
    return $s
}

# ---------- Crear presentación ----------
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Add(0)
$pres.PageSetup.SlideWidth = $W
$pres.PageSetup.SlideHeight = $H

# 1. Portada ------------------------------------------------------------
$s = NuevaDiapositiva -oscura
$s.Shapes.AddPicture($logo, 0, -1, 60, 70, 64, 64) | Out-Null
Texto $s 'TRABAJO FINAL · DJANGO' 60 160 420 20 14 $HOJA -negrita | Out-Null
Texto $s 'EcoVerde RD' 60 184 440 70 54 $BLANCO -negrita -fuente $F_TITULO | Out-Null
Texto $s 'Un sitio web para conocer y cuidar el medio ambiente de la República Dominicana' 60 262 420 60 20 'DDEFD9' | Out-Null
Texto $s '“Cuidar hoy, respirar mañana”' 60 338 420 26 18 $SOL -cursiva | Out-Null
Texto $s ("Presentan:`rAlejandro De Los Santos · Will Smith") 60 432 430 44 14 $BLANCO | Out-Null
Imagen $s (Join-Path $cap 'home.png') 520 92 392 245 -marco | Out-Null
Imagen $s (Join-Path $cap 'especies.png') 590 282 320 200 -marco | Out-Null
Notas $s 'Presentar al equipo y el nombre del proyecto. EcoVerde RD es un sitio web sobre el medio ambiente dominicano hecho con Django. Alejandro y Will se presentan.'

# 2. Introducción --------------------------------------------------------
$s = NuevaDiapositiva '01 · INTRODUCCIÓN' 'Un tema que nos afecta a todos'
$intro = @(
    'La República Dominicana tiene una enorme riqueza natural: bosques de montaña, manglares, arrecifes y especies que no existen en ningún otro lugar del planeta.',
    'Sin embargo, la deforestación, el plástico y el cambio climático la ponen en riesgo, y mucha gente no conoce esta realidad.',
    'Por eso elegimos el medio ambiente como tema de nuestro sitio web: informarse es el primer paso para cuidar.'
) -join "`r"
Texto $s $intro 48 122 470 360 17 $C_TEXTO -espacio 14 | Out-Null
$stats = @(@('12', 'especies de flora y fauna en el catálogo'), @('6', 'artículos y guías publicados'), @('9', 'páginas hechas con plantillas de Django'))
for ($i = 0; $i -lt 3; $i++) {
    $y = 122 + $i * 125
    Caja $s 560 $y 352 110 $SUAVE 0.12 | Out-Null
    Texto $s $stats[$i][0] 584 $y 100 110 48 $VERDE2 -negrita -fuente $F_TITULO -ancla 3 | Out-Null
    Texto $s $stats[$i][1] 680 $y 210 110 16 $C_TEXTO -ancla 3 | Out-Null
}
Notas $s 'Explicar por qué escogimos el tema: el país tiene una biodiversidad única y muchos retos ambientales. Los números de la derecha salen directamente de la base de datos del sitio.'

# 3. Objetivo ------------------------------------------------------------
$s = NuevaDiapositiva '02 · OBJETIVO DEL PROYECTO' '¿Qué buscamos con EcoVerde RD?'
Caja $s 48 112 864 84 $SUAVE 0.15 | Out-Null
Texto $s 'Desarrollar un sitio web dinámico con Django que informe sobre el medio ambiente dominicano, muestre contenido administrado desde una base de datos y motive a los visitantes a tomar acción.' 72 112 816 84 18 $VERDE -cursiva -ancla 3 | Out-Null
$obj = @(
    @('1', 'Informar', 'Publicar noticias, guías y artículos de opinión sobre los retos ambientales del país.'),
    @('2', 'Catalogar', 'Mostrar especies de flora y fauna con su estado de conservación, cargadas desde la base de datos.'),
    @('3', 'Motivar', 'Ofrecer consejos prácticos y un canal de contacto para que los visitantes participen.')
)
for ($i = 0; $i -lt 3; $i++) {
    $x = 48 + $i * 296
    Caja $s $x 222 272 250 $BLANCO 0.08 -sombra | Out-Null
    Circulo $s ($x + 24) 246 52 $obj[$i][0] | Out-Null
    Texto $s $obj[$i][1] ($x + 24) 316 224 30 22 $VERDE -negrita -fuente $F_TITULO | Out-Null
    Texto $s $obj[$i][2] ($x + 24) 354 224 100 16 $C_TEXTO | Out-Null
}
Notas $s 'El objetivo general y los tres objetivos específicos: informar, catalogar y motivar.'

# 4. Elementos utilizados -----------------------------------------------
$s = NuevaDiapositiva '03 · ELEMENTOS UTILIZADOS' 'Elementos de la interfaz'
$elem = @(
    @('Barra de navegación', 'Menú fijo y responsivo con la página activa resaltada.'),
    @('Carrusel', 'Tres diapositivas con imágenes y llamados a la acción.'),
    @('Listas y tarjetas', 'Listas de verificación, numeradas y tarjetas de contenido.'),
    @('Imágenes responsivas', 'Ilustraciones SVG propias que se adaptan a la pantalla.'),
    @('Modales', 'Consejo ecológico del día y ficha de cada especie.'),
    @('Alertas', 'Mensajes de Django y alertas creadas con JavaScript.'),
    @('Efectos hover', 'Cambian color, texto y fondo; tarjetas que giran.'),
    @('Formularios', 'Contacto con validación y login del administrador.')
)
for ($i = 0; $i -lt 8; $i++) {
    $x = 48 + ($i % 4) * 221; $y = 116 + [Math]::Floor($i / 4) * 182
    Caja $s $x $y 201 166 $SUAVE 0.1 | Out-Null
    Circulo $s ($x + 18) ($y + 18) 36 ('{0:D2}' -f ($i + 1)) $VERDE2 $BLANCO 13 | Out-Null
    Texto $s $elem[$i][0] ($x + 18) ($y + 66) 168 22 16 $VERDE -negrita | Out-Null
    Texto $s $elem[$i][1] ($x + 18) ($y + 92) 168 64 14 $C_TEXTO | Out-Null
}
Texto $s 'Además: favicon, logo y frase propios, metadatos para buscadores, y header y footer comunes agregados con {% include %}.' 48 482 864 20 13 $GRIS -cursiva | Out-Null
Notas $s 'Mostrar en vivo cada elemento: el menú, el carrusel del inicio, las listas, el modal del consejo, la alerta de "Me comprometo", y los efectos al pasar el mouse sobre las tarjetas.'

# 5. Tecnologías ---------------------------------------------------------
$s = NuevaDiapositiva '04 · TECNOLOGÍAS UTILIZADAS' 'Con qué lo construimos'
$tec = @(
    @('Py', 'Python 3.12', 'Lenguaje del backend: vistas, modelos y lógica del sitio.'),
    @('Dj', 'Django 5.1', 'Framework web: URLs, vistas, plantillas, ORM, login y admin.'),
    @('DB', 'SQLite', 'Base de datos con artículos, especies y mensajes de contacto.'),
    @('</>', 'HTML5 + plantillas', 'Estructura de las páginas con extends, include, block y for.'),
    @('BS', 'CSS3 + Bootstrap 5', 'Diseño responsivo y estilos propios en styles.css.'),
    @('JS', 'JavaScript', 'main.js: modales, alertas, buscador, contadores y validación.')
)
for ($i = 0; $i -lt 6; $i++) {
    $x = 48 + ($i % 3) * 296; $y = 116 + [Math]::Floor($i / 3) * 184
    Caja $s $x $y 272 166 $BLANCO 0.08 -sombra | Out-Null
    $fondoC = if ($i -eq 1) { $SOL } else { $VERDE2 }
    $colorC = if ($i -eq 1) { $C_TEXTO } else { $BLANCO }
    Circulo $s ($x + 22) ($y + 22) 50 $tec[$i][0] $fondoC $colorC 16 | Out-Null
    Texto $s $tec[$i][1] ($x + 88) ($y + 22) 170 50 19 $VERDE -negrita -ancla 3 | Out-Null
    Texto $s $tec[$i][2] ($x + 22) ($y + 88) 228 66 15 $C_TEXTO | Out-Null
}
Notas $s 'Django es el centro del proyecto. Las demás tecnologías se integran a través de las plantillas y los archivos estáticos (CSS, JS e imágenes).'

# 6. Funcionamiento interno ---------------------------------------------
$s = NuevaDiapositiva '05 · FUNCIONAMIENTO INTERNO' 'Cómo funciona por dentro: patrón MVT'
$flujo = @(
    @('Navegador', 'El usuario pide /especies/'),
    @('urls.py', 'Busca la ruta y llama a la vista'),
    @('views.py', 'Prepara los datos que necesita la página'),
    @('models.py', 'Especie.objects.all() lee la base de datos SQLite'),
    @('Template', 'especies.html extiende base.html y genera el HTML')
)
for ($i = 0; $i -lt 5; $i++) {
    $x = 48 + $i * 178
    $col = if ($i -eq 0) { $HOJA_OSC } else { $VERDE }
    Caja $s $x 118 150 150 $col 0.1 | Out-Null
    Texto $s $flujo[$i][0] ($x + 14) 132 122 44 17 $BLANCO -negrita -ancla 3 | Out-Null
    Texto $s $flujo[$i][1] ($x + 14) 182 122 78 14 'DDEFD9' | Out-Null
    if ($i -lt 4) {
        $a = $s.Shapes.AddShape(33, ($x + 154), 183, 20, 20)
        $a.Fill.ForeColor.RGB = (C $SOL); $a.Line.Visible = 0
    }
}
Caja $s 48 292 420 196 $SUAVE 0.08 | Out-Null
Texto $s 'Plantillas reutilizables' 70 306 380 24 17 $VERDE -negrita | Out-Null
$codigo = @("{% extends 'base.html' %}", "{% include 'partials/header.html' %}", '{% block content %} ... {% endblock %}', "{% include 'partials/footer.html' %}") -join "`r"
Texto $s $codigo 70 338 380 100 13 $C_TEXTO -fuente 'Consolas' -espacio 6 | Out-Null
Texto $s 'Header y footer iguales en todas las páginas.' 70 448 380 24 14 $GRIS -cursiva | Out-Null
Caja $s 492 292 420 196 $SUAVE 0.08 | Out-Null
Texto $s 'Administración y datos' 514 306 380 24 17 $VERDE -negrita | Out-Null
$adm = @('Modelos Articulo, Especie y MensajeContacto', 'Registrados en admin.py con filtros y búsqueda', 'LoginView con template propio que lleva a /admin/', 'Migración con datos iniciales y comando crear_admin') -join "`r"
Texto $s $adm 514 340 380 140 15 $C_TEXTO -vinetas -espacio 6 | Out-Null
Notas $s 'Aquí se explica el funcionamiento interno. Recorrer el flujo de una petición: urls.py -> views.py -> models.py -> template. Mostrar en el editor base.html, los partials y el archivo admin.py.'

# 7. Funcionalidades 1 ---------------------------------------------------
$s = NuevaDiapositiva '06 · FUNCIONALIDADES PRINCIPALES' 'Contenido cargado desde la base de datos'
Imagen $s (Join-Path $cap 'especies.png') 48 116 520 325 -marco | Out-Null
$f1 = @('Catálogo de 12 especies con filtro por fauna o flora', 'Buscador en vivo hecho con JavaScript', 'Ficha de cada especie en un modal', 'Noticias con categorías y página de detalle', 'Todo se puede editar desde el panel de administración') -join "`r"
Texto $s $f1 600 126 312 330 17 $C_TEXTO -vinetas -espacio 14 | Out-Null
Notas $s 'Demostrar la página de especies: filtrar por flora, buscar "iguana" y abrir una ficha. Luego abrir la sección de noticias y un artículo.'

# 8. Funcionalidades 2 ---------------------------------------------------
$s = NuevaDiapositiva '06 · FUNCIONALIDADES PRINCIPALES' 'Login y panel de administración'
Imagen $s (Join-Path $cap 'login.png') 48 116 420 263 -marco | Out-Null
Imagen $s (Join-Path $cap 'admin.jpg') 492 116 420 266 -marco | Out-Null
Texto $s 'Login hecho con las plantillas de Django: al iniciar sesión lleva directo al área de administración.' 48 398 420 44 15 $C_TEXTO | Out-Null
Texto $s 'Desde el admin se crean, editan y eliminan artículos y especies, y se leen los mensajes de contacto.' 492 398 420 44 15 $C_TEXTO | Out-Null
Caja $s 48 456 864 36 $SUAVE 0.3 | Out-Null
Texto $s 'Usuario administrador creado por el equipo:   python manage.py crear_admin' 66 456 830 36 14 $VERDE -negrita -ancla 3 | Out-Null
Notas $s 'Iniciar sesión en vivo, cambiar el estado de conservación de una especie en el admin y mostrar que el cambio aparece en el sitio.'

# 9. Funcionalidades 3 ---------------------------------------------------
$s = NuevaDiapositiva '06 · FUNCIONALIDADES PRINCIPALES' 'Contacto, correos y redes sociales'
Imagen $s (Join-Path $cap 'contacto.png') 392 116 520 325 -marco | Out-Null
$f3 = @('Formulario validado en el navegador (JavaScript) y en el servidor (Django)', 'Envía un correo con send_mail (Gmail o consola)', 'Guarda cada mensaje en la base de datos', 'Íconos de X, Instagram, Facebook, LinkedIn y GitHub', 'Alerta de confirmación al enviar') -join "`r"
Texto $s $f3 48 126 316 330 17 $C_TEXTO -vinetas -espacio 12 | Out-Null
Notas $s 'Enviar un mensaje de prueba y mostrar el correo en la consola del servidor (o en Gmail si está configurado). Mostrar el mensaje guardado en el admin.'

# 10. Oportunidades de mejora --------------------------------------------
$s = NuevaDiapositiva '07 · OPORTUNIDADES DE MEJORA' 'Lo que nos gustaría agregar'
$mej = @(
    @('Publicar el sitio', 'Subirlo a internet (PythonAnywhere o Render) con dominio propio.'),
    @('Fotos reales', 'Subir imágenes desde el admin con ImageField y Pillow.'),
    @('Mapa interactivo', 'Ubicar las áreas protegidas y los avistamientos de especies.'),
    @('Usuarios y comentarios', 'Registro de visitantes y comentarios en los artículos.'),
    @('Boletín y buscador', 'Suscripción por correo y búsqueda general en el sitio.'),
    @('Calidad', 'Pruebas automatizadas y versión en inglés.')
)
for ($i = 0; $i -lt 6; $i++) {
    $x = 48 + ($i % 2) * 444; $y = 116 + [Math]::Floor($i / 2) * 124
    Caja $s $x $y 420 108 $SUAVE 0.12 | Out-Null
    Circulo $s ($x + 20) ($y + 29) 50 ("{0}" -f ($i + 1)) $VERDE2 | Out-Null
    Texto $s $mej[$i][0] ($x + 88) ($y + 18) 312 24 18 $VERDE -negrita | Out-Null
    Texto $s $mej[$i][1] ($x + 88) ($y + 46) 312 50 15 $C_TEXTO | Out-Null
}
Notas $s 'Ideas para una siguiente versión del proyecto.'

# 11. Conclusión ---------------------------------------------------------
$s = NuevaDiapositiva -oscura
Texto $s '08 · CONCLUSIÓN' 60 60 400 18 12 $HOJA -negrita | Out-Null
Texto $s 'Lo que aprendimos' 60 80 500 56 40 $BLANCO -negrita -fuente $F_TITULO | Out-Null
$conc = @(
    'Pusimos en práctica todo lo aprendido: HTML, CSS, Bootstrap, JavaScript, Python y Django trabajando juntos en un sitio real.',
    'Entendimos el patrón MVT, las plantillas reutilizables, los modelos y la base de datos, y el valor del panel de administración para manejar el contenido sin tocar el código.',
    'Y lo hicimos sobre un tema que nos importa: cuidar la naturaleza dominicana.'
) -join "`r"
Texto $s $conc 60 160 480 320 17 'E3F1E6' -espacio 14 | Out-Null
Caja $s 590 120 322 300 $VERDE2 0.08 | Out-Null
$s.Shapes.AddPicture($logo, 0, -1, 719, 146, 64, 64) | Out-Null
Texto $s '¡Gracias!' 590 226 322 64 48 $SOL -negrita -fuente $F_TITULO -alinear 2 | Out-Null
Texto $s '¿Preguntas?' 590 292 322 30 22 $BLANCO -alinear 2 | Out-Null
Texto $s 'github.com/[usuario]/ecoverde-rd' 590 360 322 22 14 'DDEFD9' -alinear 2 | Out-Null
Notas $s 'Cerrar con lo aprendido, agradecer y abrir espacio para preguntas. Reemplazar el enlace de GitHub por el del repositorio del equipo.'

# ---------- Guardar y exportar vistas previas ----------
if (Test-Path $salida) { Remove-Item $salida }
$pres.SaveAs($salida, 24)
$prev = Join-Path $raiz 'presentacion\vista_previa'
New-Item -ItemType Directory -Force $prev | Out-Null
Get-ChildItem $prev -Filter *.png | Remove-Item
for ($i = 1; $i -le $pres.Slides.Count; $i++) {
    $pres.Slides.Item($i).Export((Join-Path $prev ("diapositiva-{0:D2}.png" -f $i)), 'PNG', 1600, 900)
}
$pres.Close()
$ppt.Quit()
Write-Output "Presentación guardada en $salida"
