from django.urls import path, include
from . import views

urlpatterns = [

    ################### SPENCER SITE PAGES #########################
    # path('', views.home, name='home'),
    # path('cordial-invite', views.invite, name='cordial-invite'),
    # path('agenda', views.agenda, name='agenda'),
    # path('homeagain', views.homeagain, name='homeagain'),
    ################################################################

    path('', views.homepage, name='homepage'),
    path('gallery', views.gallery, name='gallery'),
    path('contact/submit/', views.contact_submit, name='contact_submit'),
    # path('shop', views.shop, name='shop'),
    # path('cart', views.cart, name='cart'),
    # path('item', views.item, name='item'),
]