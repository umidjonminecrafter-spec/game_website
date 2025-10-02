from django.shortcuts import render

from play.models import Product,Falrew
from django.views.generic import CreateView,UpdateView,DeleteView


# Create your views here.
def index(request):
    products = Product.objects.all()
    caro = products.filter(joylash = "caro")
    pro = products.filter(joylash = "pro")
    yigmoq = {
        "caro" : caro,
        "pro" : pro,
    }
    return render(request, "index.html", context = yigmoq)
def about(request):
    products = Falrew.objects.all()
    sara = products.filter(joylash = "sara")
    wet = products.filter(joylash = "wet")
    yigma = {
        "sara" : sara,
        "wet" : wet,
    }
    return render(request, "about.html", context = yigma)
def detal(request,id):
    product=Product.objects.get(id=id)
    return render(request,'detal.html',context={'object':product})
def manager(request,id):
    product=Product.objects.get(id=id)
    return render(request,'manager.html',context={'pizzy':product})
class ProductCreateView(CreateView):
    model = Product
    template_name = "crud/product_create.html"
    fields = "__all__"
    success_url = "/"
class ProductUpdateView(UpdateView):
    model = Product
    template_name = "crud/product_update.html"
    fields = "__all__"
    success_url = "/"
class ProductDeleteView(DeleteView):
    model = Product
    template_name = "crud/product_delete.html"
    success_url = "/"

