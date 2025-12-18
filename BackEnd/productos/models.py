from django.db import models

# Create your models here.
class Producto(models.Model):
    titulo = models.CharField(max_length=100)
    precio = models.PositiveIntegerField()
    descripcion = models.TextField()
    imagen = models.URLField(max_length=200)
    categoria = models.CharField(max_length=100)
    
    def __str__(self):
        return self.titulo    