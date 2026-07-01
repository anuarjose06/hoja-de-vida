from django.db import models

# Create your models

class Contactar(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    opinion = models.TextField(null=True)

    