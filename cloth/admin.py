from django.contrib import admin
from cloth.models import Cloth, Buyer, Purchase, PurchasedItemBarcode, PurchaseReview

admin.site.register(Cloth)
admin.site.register(Buyer)
admin.site.register(Purchase)
admin.site.register(PurchasedItemBarcode)
admin.site.register(PurchaseReview)