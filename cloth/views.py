from django.shortcuts import get_object_or_404, render
from cloth.models import Purchase
from django.db.models import Avg

def cloth_list_view(request):
    purchase = Purchase.objects.none()

    if request.method == "GET":
        purchase = (Purchase.objects.select_related("cloth", "buyer").annotate(product_avg_grade=Avg("cloth__purchases__reviews__grade")))

    return render(request, "cloth_list.html", {"purchase": purchase})