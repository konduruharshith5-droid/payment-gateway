from django.db import models

# Create your models here.
class product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=25)
    category = models.CharField(max_length=25)
    price = models.IntegerField()
    desc = models.CharField(max_length=100)
    image = models.ImageField(upload_to="images", default = "")
    time = models.DateField()

    def __str__(self):
        return self.product_name