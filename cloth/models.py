from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db.models import Avg


class Cloth(models.Model):
    cloth_name = models.CharField(max_length=99, verbose_name="Cloth name")

    def __str__(self):
        return self.cloth_name

    def average_grade(self):
        result = self.purchases.aggregate(avg_grade=Avg("reviews__grade"))
        return result["avg_grade"]



class Buyer(models.Model):
    buyer_name = models.CharField(max_length=99, verbose_name="Buyer name")

    def __str__(self):
        return self.buyer_name


class Purchase(models.Model):
    cloth = models.ForeignKey(Cloth, on_delete=models.CASCADE, related_name="purchases")
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE, related_name="purchases")
    purchased_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.buyer} bought {self.cloth}"


class PurchasedItemBarcode(models.Model):
    purchase = models.OneToOneField(Purchase, on_delete=models.CASCADE, related_name="barcode")
    code = models.CharField(max_length=99, unique=True)

    def __str__(self):
        return f"{self.purchase}: {self.code}"


class PurchaseReview(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name="reviews")
    comment = models.TextField(blank=True)
    grade = models.FloatField(default=2.5, validators=[MinValueValidator(0.5), MaxValueValidator(5.0)])

    def __str__(self):
        return f"{self.purchase}: {self.grade}"