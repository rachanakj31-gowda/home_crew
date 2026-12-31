from django.db import models

from django.db import models

class Category(models.Model):

    name = models.CharField(max_length=100,unique=True)

    image = models.URLField(blank=True)
    

    description = models.TextField(blank=True)
    is_active=models.BooleanField(default=True)


    class Meta:
        verbose_name_plural="categories"
        

    def __str__(self):
        return self.name


class Service(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='services'
    )

    name = models.CharField(max_length=150)

    description = models.TextField()

    whats_included = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration_minutes = models.PositiveIntegerField()

    image = models.ImageField(
        upload_to='services/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name