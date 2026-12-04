from django.db import models
from django.templatetags.static import static
from django.urls import reverse
from django.utils import timezone


def resolver_imagen(valor):
    """Permite guardar una URL completa o una ruta dentro de /static/."""
    if valor.startswith(('http://', 'https://')):
        return valor
    return static(valor)


class Articulo(models.Model):
    CATEGORIAS = [
        ('noticia', 'Noticia'),
        ('guia', 'Guía práctica'),
        ('opinion', 'Opinión'),
    ]

    titulo = models.CharField('título', max_length=150)
    slug = models.SlugField(unique=True, help_text='Parte de la URL. Ej.: reciclaje-en-casa')
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='noticia')
    resumen = models.CharField(max_length=250)
    contenido = models.TextField(help_text='Separa los párrafos con una línea en blanco.')
    imagen = models.CharField(
        max_length=300,
        default='core/img/bosque.svg',
        help_text='Ruta dentro de static (core/img/...) o una URL completa.',
    )
    autor = models.CharField(max_length=100, default='Equipo EcoVerde')
    fecha = models.DateTimeField(default=timezone.now)
    publicado = models.BooleanField(default=True)

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'artículo'
        verbose_name_plural = 'artículos'

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse('articulo_detalle', args=[self.slug])

    @property
    def imagen_url(self):
        return resolver_imagen(self.imagen)


class Especie(models.Model):
    TIPOS = [
        ('fauna', 'Fauna'),
        ('flora', 'Flora'),
    ]
    ESTADOS = [
        ('LC', 'Preocupación menor'),
        ('VU', 'Vulnerable'),
        ('EN', 'En peligro'),
        ('CR', 'En peligro crítico'),
    ]

    nombre = models.CharField(max_length=100)
    nombre_cientifico = models.CharField('nombre científico', max_length=120)
    tipo = models.CharField(max_length=10, choices=TIPOS, default='fauna')
    estado = models.CharField('estado de conservación', max_length=2, choices=ESTADOS, default='LC')
    habitat = models.CharField('hábitat', max_length=150)
    descripcion = models.TextField('descripción')
    imagen = models.CharField(
        max_length=300,
        default='core/img/especie.svg',
        help_text='Ruta dentro de static (core/img/...) o una URL completa.',
    )
    endemica = models.BooleanField('endémica de La Española', default=False)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'especie'
        verbose_name_plural = 'especies'

    def __str__(self):
        return f'{self.nombre} ({self.nombre_cientifico})'

    @property
    def imagen_url(self):
        return resolver_imagen(self.imagen)

    @property
    def estado_color(self):
        return {'LC': 'success', 'VU': 'warning', 'EN': 'orange', 'CR': 'danger'}[self.estado]


class MensajeContacto(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    asunto = models.CharField(max_length=150)
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'mensaje de contacto'
        verbose_name_plural = 'mensajes de contacto'

    def __str__(self):
        return f'{self.nombre} – {self.asunto}'
