from django.db import models
from django.core.exceptions import ValidationError

class Marca(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre


# 🆕 MODELO NUEVO: Colecciones de la Tienda (Ej: Deportivos, Clásicos, Cronógrafos)
class Coleccion(models.Model):
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre de la Colección")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción de la Colección")

    class Meta:
        verbose_name = "Colección"
        verbose_name_plural = "Colecciones"

    def __str__(self):
        return self.nombre


class Reloj(models.Model):
    OPCIONES_MOVIMIENTO = [
        ('CUARZO', 'Cuarzo (Batería)'),
        ('AUTOMATICO', 'Automático'),
        ('MANUAL', 'Cuerda Manual'),
    ]

    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name='relojes')
    
    # 🆕 INTEGRACIÓN: Relación con Colección (Permite que un reloj pertenezca opcionalmente a una colección)
    coleccion = models.ForeignKey(Coleccion, on_delete=models.SET_NULL, null=True, blank=True, related_name='relojes', verbose_name="Colección")
    
    modelo = models.CharField(max_length=150)
    precio = models.IntegerField() 
    descripcion = models.TextField(blank=True)
    movimiento = models.CharField(max_length=20, choices=OPCIONES_MOVIMIENTO, default='CUARZO')
    stock = models.IntegerField(default=0)
    disponible = models.BooleanField(default=True)
    imagen = models.ImageField(upload_to='relojes/', blank=True, null=True)
    
    # 📌 Controles de posición en la interfaz (Las 3 casillas juntas)
    mas_vendido = models.BooleanField(default=False, verbose_name="¿Es de Alta Demanda / Más Vendido?")
    pieza_exhibicion = models.BooleanField(default=False, verbose_name="¿Es Pieza de Exhibición (Alta Gama - Columna Izquierda)?")
    exclusivo = models.BooleanField(default=False, verbose_name="¿Es una pieza Exclusiva / Edición Especial?") 
    
    descripcion_larga = models.TextField(blank=True, null=True, verbose_name="Descripción Larga para Exhibición")

    def __str__(self):
        return f"{self.marca.nombre} - {self.modelo}"
    
    class Meta:
        verbose_name = "Reloj"
        verbose_name_plural = "Relojes"


# Asegúrate de que las últimas líneas de tu tienda/models.py se vean exactamente así:

class ConfiguracionTienda(models.Model):
    titulo_seccion = models.CharField(max_length=200, default="Curaduría de Alta Gama", verbose_name="Título Principal")
    subtitulo_seccion = models.CharField(max_length=200, default="Piezas seleccionadas — Edición Limitada", verbose_name="Subtítulo")
    mensaje_alerta = models.TextField(blank=True, null=True, verbose_name="Texto o Banner de Alerta (Opcional)")

    class Meta:
        verbose_name = "Configuración de la Tienda"
        verbose_name_plural = "Configuraciones de la Tienda"

    # 4 espacios para la función
    def clean(self):
        # 8 espacios para el contenido de la función
        if ConfiguracionTienda.objects.exclude(pk=self.pk).exists():
            raise ValidationError("Ya existe una configuración global activa. Modifica la existente en lugar de crear una nueva.")

    # 4 espacios para la función (Línea 75)
    def save(self, *args, **kwargs):
        # 8 espacios estrictos aquí abajo
        self.full_clean()
        super(ConfiguracionTienda, self).save(*args, **kwargs)

    # 4 espacios para la función
    def __str__(self):
        # 8 espacios para el contenido
        return "Configuración Activa de SOZA"