import json

from django.conf import settings
from django.contrib import messages
from django.contrib.staticfiles import finders
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactoForm
from .models import Articulo, Especie


def home(request):
    contexto = {
        'articulos': Articulo.objects.filter(publicado=True)[:3],
        'especies_destacadas': Especie.objects.filter(endemica=True)[:4],
        'total_especies': Especie.objects.count(),
        'total_articulos': Articulo.objects.filter(publicado=True).count(),
    }
    return render(request, 'core/home.html', contexto)


def nosotros(request):
    return render(request, 'core/nosotros.html')


def consejos(request):
    return render(request, 'core/consejos.html')


def articulos(request):
    lista = Articulo.objects.filter(publicado=True)
    categoria = request.GET.get('categoria')
    if categoria:
        lista = lista.filter(categoria=categoria)
    return render(request, 'core/articulos.html', {
        'articulos': lista,
        'categorias': Articulo.CATEGORIAS,
        'categoria_actual': categoria,
    })


def articulo_detalle(request, slug):
    articulo = get_object_or_404(Articulo, slug=slug, publicado=True)
    relacionados = Articulo.objects.filter(publicado=True).exclude(pk=articulo.pk)[:3]
    return render(request, 'core/articulo_detalle.html', {
        'articulo': articulo,
        'parrafos': [p.strip() for p in articulo.contenido.split('\n\n') if p.strip()],
        'relacionados': relacionados,
    })


def especies(request):
    lista = Especie.objects.all()
    tipo = request.GET.get('tipo')
    if tipo:
        lista = lista.filter(tipo=tipo)
    return render(request, 'core/especies.html', {
        'especies': lista,
        'tipo_actual': tipo,
        'estados': Especie.ESTADOS,
    })


def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            mensaje = form.save()
            send_mail(
                subject=f'[EcoVerde RD] {mensaje.asunto}',
                message=(
                    f'Nuevo mensaje desde el sitio web\n\n'
                    f'Nombre: {mensaje.nombre}\n'
                    f'Correo: {mensaje.correo}\n\n'
                    f'{mensaje.mensaje}'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            messages.success(request, f'¡Gracias, {mensaje.nombre}! Tu mensaje fue enviado correctamente.')
            return redirect('contacto')
        messages.error(request, 'Revisa los campos marcados en rojo.')
    else:
        form = ContactoForm()
    return render(request, 'core/contacto.html', {'form': form})


def privacidad(request):
    return render(request, 'core/privacidad.html')


def creditos(request):
    ruta = finders.find('core/img/fotos/creditos.json')
    with open(ruta, encoding='utf-8') as archivo:
        fotos = json.load(archivo)
    return render(request, 'core/creditos.html', {'fotos': fotos.values()})
