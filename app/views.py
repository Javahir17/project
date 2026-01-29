from django.views.generic import TemplateView

from app.models import Product, Best, Category, Contact


# from app.models import Product


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pro']= Product.objects.all()
        context['best'] = Best.objects.all()
        context['range'] = range(1, 6)
        return context

class AboutView(TemplateView):
    template_name = 'about.html'

class ContactView(TemplateView):
    template_name = 'contact.html'

    def post(self, request, *args, **kwargs):
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect('contact')

class ShopView(TemplateView):
    template_name = 'shop.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products']= Product.objects.all()
        context['category'] = Category.objects.all()
        context['range'] = range(1, 6)
        return context

class ShopsingleView(TemplateView):
    template_name = 'shop-single.html'

from django.shortcuts import render, redirect

# Create your views here.
