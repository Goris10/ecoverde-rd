"""Cambia las ilustraciones de especies y artículos por fotos reales de Wikimedia Commons.

Los autores y licencias de cada foto están en core/static/core/img/fotos/creditos.json
y se muestran en la página /creditos/.
"""
from django.db import migrations

ESPECIES = {
    'Amazona ventralis': 'cotorra',
    'Dulus dominicus': 'cigua',
    'Solenodon paradoxus': 'solenodonte',
    'Cyclura cornuta': 'iguana',
    'Cyclura ricordii': 'ricordi',
    'Trichechus manatus manatus': 'manati',
    'Eretmochelys imbricata': 'carey',
    'Pinus occidentalis': 'pino',
    'Leuenbergeria quisqueyana': 'rosa',
    'Swietenia mahagoni': 'caoba',
    'Rhizophora mangle': 'mangle',
}

ARTICULOS = {
    'manglares-guardianes-de-la-costa': ('manglar', 'core/img/manglar.svg'),
    'reciclaje-en-casa': ('reciclaje', 'core/img/reciclaje.svg'),
    'sargazo-en-las-playas': ('sargazo', 'core/img/sargazo.svg'),
    'reforestar-cordillera-central': ('pino', 'core/img/bosque.svg'),
    'opinion-solenodonte': ('solenodonte', 'core/img/esp-solenodonte.svg'),
    'plasticos-de-un-solo-uso': ('plastico', 'core/img/plastico.svg'),
}


def poner_fotos(apps, schema_editor):
    Especie = apps.get_model('core', 'Especie')
    Articulo = apps.get_model('core', 'Articulo')
    for cientifico, foto in ESPECIES.items():
        Especie.objects.filter(nombre_cientifico=cientifico).update(imagen=f'core/img/fotos/{foto}.jpg')
    for slug, (foto, _) in ARTICULOS.items():
        Articulo.objects.filter(slug=slug).update(imagen=f'core/img/fotos/{foto}.jpg')


def volver_a_ilustraciones(apps, schema_editor):
    Especie = apps.get_model('core', 'Especie')
    Articulo = apps.get_model('core', 'Articulo')
    for cientifico, foto in ESPECIES.items():
        Especie.objects.filter(nombre_cientifico=cientifico).update(imagen=f'core/img/esp-{foto}.svg')
    for slug, (_, svg) in ARTICULOS.items():
        Articulo.objects.filter(slug=slug).update(imagen=svg)


class Migration(migrations.Migration):
    dependencies = [('core', '0002_datos_iniciales')]
    operations = [migrations.RunPython(poner_fotos, volver_a_ilustraciones)]
