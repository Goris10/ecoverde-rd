"""Carga artículos y especies de ejemplo para que el sitio tenga contenido desde el inicio."""
from datetime import timedelta

from django.db import migrations
from django.utils import timezone

ARTICULOS = [
    {
        'titulo': 'Los manglares: guardianes silenciosos de nuestras costas',
        'slug': 'manglares-guardianes-de-la-costa',
        'categoria': 'guia',
        'imagen': 'core/img/manglar.svg',
        'resumen': 'Protegen la costa de las tormentas, filtran el agua y sirven de criadero a peces y crustáceos. Te contamos por qué son tan importantes.',
        'contenido': (
            'Los manglares son bosques que crecen donde el agua dulce de los ríos se mezcla con el agua salada del mar. '
            'En la República Dominicana los encontramos en lugares como Montecristi, la bahía de Samaná y Los Haitises.\n\n'
            'Sus raíces enredadas frenan la fuerza de las olas y reducen la erosión durante huracanes y tormentas. '
            'Además, atrapan sedimentos y contaminantes, lo que ayuda a mantener limpias las aguas donde viven los arrecifes.\n\n'
            'Muchas de las especies de peces que llegan a nuestra mesa pasan sus primeras etapas de vida protegidas entre las raíces del mangle. '
            'Por eso, cuidar los manglares también es cuidar la pesca y la economía de las comunidades costeras.\n\n'
            '¿Cómo ayudar? No cortes mangle para leña o carbón, no arrojes basura en canales y lagunas, y apoya los proyectos locales de reforestación costera.'
        ),
        'dias': 2,
    },
    {
        'titulo': 'Reciclaje en casa: guía paso a paso para empezar hoy',
        'slug': 'reciclaje-en-casa',
        'categoria': 'guia',
        'imagen': 'core/img/reciclaje.svg',
        'resumen': 'Separar los residuos es más fácil de lo que parece. Con cuatro recipientes y unos buenos hábitos tu hogar puede reducir mucho su basura.',
        'contenido': (
            'El primer paso es separar. Coloca recipientes distintos para papel y cartón, plástico, vidrio y residuos orgánicos.\n\n'
            'Enjuaga los envases antes de guardarlos: los restos de comida dificultan el reciclaje y generan malos olores. '
            'Aplasta las botellas y las cajas para que ocupen menos espacio.\n\n'
            'Los restos de frutas, vegetales, café y cáscaras de huevo pueden convertirse en compost, un abono natural excelente para las plantas.\n\n'
            'Por último, busca los centros de acopio de tu municipio. Muchas empresas y fundaciones reciben plástico, cartón y vidrio para darles una nueva vida.'
        ),
        'dias': 6,
    },
    {
        'titulo': 'Sargazo en las playas: qué es y por qué llega cada año',
        'slug': 'sargazo-en-las-playas',
        'categoria': 'noticia',
        'imagen': 'core/img/sargazo.svg',
        'resumen': 'Las grandes acumulaciones de esta macroalga afectan el turismo y la vida marina del Caribe. Explicamos sus causas y cómo se maneja.',
        'contenido': (
            'El sargazo es una macroalga marrón que flota en el océano Atlántico. En mar abierto es un hábitat valioso para tortugas y peces jóvenes.\n\n'
            'El problema aparece cuando llega en grandes cantidades a la costa: al descomponerse libera malos olores, oscurece el agua y afecta a los corales y pastos marinos.\n\n'
            'Los científicos relacionan su aumento con el calentamiento del océano y con el exceso de nutrientes que llegan al mar desde ríos y zonas agrícolas.\n\n'
            'Para enfrentarlo se combinan barreras en el mar, limpieza manual de playas y proyectos que buscan aprovechar el sargazo como abono o material de construcción.'
        ),
        'dias': 9,
    },
    {
        'titulo': 'Reforestar la Cordillera Central para proteger el agua',
        'slug': 'reforestar-cordillera-central',
        'categoria': 'noticia',
        'imagen': 'core/img/bosque.svg',
        'resumen': 'En las montañas nacen los principales ríos del país. Sembrar árboles nativos ayuda a que el agua siga llegando a ciudades y campos.',
        'contenido': (
            'Ríos como el Yaque del Norte, el Yaque del Sur y el Nizao nacen en la Cordillera Central. De ellos dependen el agua potable, la agricultura y la energía de millones de personas.\n\n'
            'Cuando se pierde la cobertura de bosque, la lluvia arrastra el suelo, los ríos se llenan de sedimentos y las presas pierden capacidad.\n\n'
            'Las jornadas de reforestación con especies nativas como el pino criollo, la caoba y el cedro ayudan a recuperar el suelo y a regular el caudal de los ríos.\n\n'
            'Participar en una jornada de siembra es una actividad excelente para escuelas, universidades y grupos de amigos.'
        ),
        'dias': 14,
    },
    {
        'titulo': 'Opinión: el solenodonte merece ser nuestro orgullo nacional',
        'slug': 'opinion-solenodonte',
        'categoria': 'opinion',
        'imagen': 'core/img/esp-solenodonte.svg',
        'resumen': 'Es uno de los pocos mamíferos venenosos del mundo y sobrevivió a la era de los dinosaurios. Aun así, pocos dominicanos lo conocen.',
        'contenido': (
            'El solenodonte de La Española es un pequeño mamífero nocturno que vive en los bosques de la isla. Su linaje es tan antiguo que convivió con los dinosaurios.\n\n'
            'Hoy enfrenta amenazas como la pérdida de bosques y los perros y gatos sueltos. Por eso está considerado en peligro de extinción.\n\n'
            'Creemos que debería ser tan famoso como la cigua palmera: es una especie única que solo existe en nuestra isla y un símbolo perfecto de lo que podemos perder.\n\n'
            'Conocerlo es el primer paso para protegerlo. Compartir información sobre él también cuenta.'
        ),
        'dias': 20,
    },
    {
        'titulo': 'Plásticos de un solo uso: el enemigo que flota',
        'slug': 'plasticos-de-un-solo-uso',
        'categoria': 'opinion',
        'imagen': 'core/img/plastico.svg',
        'resumen': 'Sorbetes, fundas y vasos desechables se usan unos minutos pero tardan cientos de años en degradarse. ¿Qué podemos hacer?',
        'contenido': (
            'Gran parte del plástico que usamos una sola vez termina en cañadas, ríos y finalmente en el mar.\n\n'
            'Las tortugas marinas confunden las fundas plásticas con medusas, y muchos peces y aves ingieren pequeños fragmentos llamados microplásticos.\n\n'
            'Cambiar algunos hábitos tiene un gran impacto: llevar tu propia botella y bolsa, rechazar sorbetes y preferir productos con menos empaque.\n\n'
            'Los cambios individuales, sumados a buenas políticas de manejo de residuos, son la mejor forma de mantener limpias nuestras costas.'
        ),
        'dias': 27,
    },
]

ESPECIES = [
    ('Cotorra de La Española', 'Amazona ventralis', 'fauna', 'VU', 'Bosques húmedos y montanos', True, 'esp-cotorra',
     'Loro verde con frente blanca y mejillas rojizas. Es muy sociable y ruidoso. Su principal amenaza es la captura ilegal para tenerla como mascota y la pérdida de bosques.'),
    ('Cigua palmera', 'Dulus dominicus', 'fauna', 'LC', 'Zonas abiertas con palmas reales', True, 'esp-cigua',
     'Ave nacional de la República Dominicana. Construye grandes nidos comunitarios en lo alto de las palmas reales, donde viven varias parejas a la vez.'),
    ('Solenodonte', 'Solenodon paradoxus', 'fauna', 'EN', 'Bosques secos y húmedos', True, 'esp-solenodonte',
     'Mamífero nocturno de hocico largo, uno de los pocos mamíferos venenosos del mundo. Es un verdadero fósil viviente amenazado por perros, gatos y la deforestación.'),
    ('Jutía de La Española', 'Plagiodontia aedium', 'fauna', 'EN', 'Bosques y zonas rocosas', True, 'esp-hutia',
     'Roedor endémico que vive en árboles y cuevas. Se alimenta de hojas, frutos y corteza. Es muy sensible a la pérdida de su hábitat y a la cacería.'),
    ('Iguana rinoceronte', 'Cyclura cornuta', 'fauna', 'EN', 'Bosques secos y costas del suroeste', True, 'esp-iguana',
     'Gran iguana gris con pequeños cuernos en el hocico. Puede vivir varias décadas. Es frecuente en el Parque Nacional Jaragua y la isla Cabritos.'),
    ('Iguana de Ricord', 'Cyclura ricordii', 'fauna', 'CR', 'Bosque seco cerca del Lago Enriquillo', True, 'esp-ricordi',
     'Una de las iguanas más amenazadas del planeta. Sobrevive en muy pocas localidades del suroeste de la isla y depende de programas de conservación.'),
    ('Manatí antillano', 'Trichechus manatus manatus', 'fauna', 'EN', 'Bahías, lagunas costeras y desembocaduras', False, 'esp-manati',
     'Mamífero marino herbívoro y tranquilo que se alimenta de pastos marinos. Las hélices de embarcaciones y las redes de pesca son sus mayores peligros.'),
    ('Tortuga carey', 'Eretmochelys imbricata', 'fauna', 'CR', 'Arrecifes de coral y playas de anidación', False, 'esp-carey',
     'Tortuga marina de caparazón muy vistoso. Fue cazada durante siglos para fabricar artesanías. Comprar objetos de carey es ilegal y la pone en peligro.'),
    ('Pino criollo', 'Pinus occidentalis', 'flora', 'EN', 'Montañas de la Cordillera Central', True, 'esp-pino',
     'Pino endémico de La Española que forma bosques en las zonas altas. Protege los suelos de montaña y las cuencas donde nacen los principales ríos.'),
    ('Rosa de Bayahíbe', 'Leuenbergeria quisqueyana', 'flora', 'CR', 'Bosque seco costero de Bayahíbe', True, 'esp-rosa',
     'Flor nacional de la República Dominicana. Es un cactus con hojas y flores rosadas que solo crece en una pequeña zona del este del país.'),
    ('Caoba', 'Swietenia mahagoni', 'flora', 'VU', 'Bosques secos y semihúmedos', False, 'esp-caoba',
     'Árbol nacional dominicano, famoso por su madera fina. La tala excesiva redujo mucho sus poblaciones silvestres; hoy se promueve en jornadas de reforestación.'),
    ('Mangle rojo', 'Rhizophora mangle', 'flora', 'LC', 'Costas, lagunas y desembocaduras', False, 'esp-mangle',
     'Árbol de raíces aéreas que crece en agua salada. Forma los manglares que protegen la costa y sirven de criadero a peces, aves y crustáceos.'),
]


def cargar(apps, schema_editor):
    Articulo = apps.get_model('core', 'Articulo')
    Especie = apps.get_model('core', 'Especie')
    ahora = timezone.now()
    for datos in ARTICULOS:
        datos = dict(datos)
        dias = datos.pop('dias')
        Articulo.objects.get_or_create(slug=datos['slug'], defaults={**datos, 'fecha': ahora - timedelta(days=dias)})
    for nombre, cientifico, tipo, estado, habitat, endemica, img, descripcion in ESPECIES:
        Especie.objects.get_or_create(
            nombre_cientifico=cientifico,
            defaults=dict(nombre=nombre, tipo=tipo, estado=estado, habitat=habitat, endemica=endemica,
                          imagen=f'core/img/{img}.svg', descripcion=descripcion),
        )


def borrar(apps, schema_editor):
    apps.get_model('core', 'Articulo').objects.filter(slug__in=[a['slug'] for a in ARTICULOS]).delete()
    apps.get_model('core', 'Especie').objects.filter(nombre_cientifico__in=[e[1] for e in ESPECIES]).delete()


class Migration(migrations.Migration):
    dependencies = [('core', '0001_initial')]
    operations = [migrations.RunPython(cargar, borrar)]
