from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render
from .models import ArtPiece
from .forms import ContactForm

# Display a simple welcome page where users can navigate to various pages. 
# Initially, let's start with an about page.

def homepage(request):
    return render(request, 'ardenapp/homepage.html', {'form': ContactForm()})


def contact_submit(request):
    if request.method != 'POST':
        return JsonResponse(
            {'status': 'error', 'message': 'Invalid request method'},
            status=405,
        )

    form = ContactForm(request.POST)
    if not form.is_valid():
        return JsonResponse(
            {'status': 'error', 'errors': form.errors.get_json_data()},
            status=400,
        )

    name = form.cleaned_data['name']
    email = form.cleaned_data['email']
    message = form.cleaned_data['message']
    send_mail(
        subject='New Message from Portfolio Website',
        message=f'Name: {name}\nEmail: {email}\nMessage: {message}',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CONTACT_EMAIL],
        #reply_to=[email],
        fail_silently=False,
    )
    return JsonResponse({'status': 'success'})

def gallery(request):
    # When the user clicks through to the gallery, 
    # I need to pull all relevant images from the sqlite database to host them 
    # On the page
    allPieces = ArtPiece.objects.all()
    result = {
        'pieces': allPieces
    }
    print(result)
    return render(request, 'ardenapp/gallery.html', result)




############## SPENCER SITE PAGES ####################################
def home(request):
    if request.method == 'POST':
        #trying to make it so that revisiting a page doesnt replay animations
        name = {
            'name': request.POST.get('name'),
        } 
        return render(request, 'ardenapp/namegiven.html', name)
    else: 
        return render(request, 'ardenapp/home.html')
    
#for when he's revisiting and doesn't need the animations 
def homeagain(request):
    if request.method == 'POST':
        #trying to make it so that revisiting a page doesnt replay animations
        name = {
            'name': request.POST.get('name'),
        } 
        return render(request, 'ardenapp/namegiven.html', name)
    else: 
        return render(request, 'ardenapp/homeagain.html')

def invite(request):
    return render(request, 'ardenapp/cordialinvite.html')

def agenda(request):
    return render(request, 'ardenapp/agenda.html')