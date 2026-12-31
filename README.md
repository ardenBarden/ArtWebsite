# ArtWebsite
Building a simple interface to display my art pieces, and possibly route people to my insta to interact/commission/buy.

Working with Django because that's what I used most recently, and because I know how to connect a Django project to PythonAnywhere, so that I can run my site for free!

First time running:
'''
pip install django
django-admin startproject artwebsite
cd artwebsite
python manage.py startapp site
'''

artwebsite is the name of the project itself, and ardenapp is the smaller application within it that houses the specific components for the site.

All spencer-related pages and views are either commented to the side for safekeeping, or they are kept in a named folder.

The Django project operates via pages which are served through URLS. These must exist in ardenapp/urls.py, and they must map to a corresponding function in views.py. These functions must return an HTML file in ardenapp/templates/ardenapp, although deployment to PythonAnywhere may require that they exist elsewhere. 

If changes are made to the SQlite database structure: 

''' python manage.py makemigrations'''

https://www.w3schools.com/django/django_urls.php

Note that if you make a change to the css and the changes aren't immediately visible, try cmd + f5. 

PythonAnywhere app skeleton has been tentatively created. Link for cloning project into bash console:
https://mobilepreview.online/

Link for creating github SSH key, which will need to be put in .gitignore and stored with project:
https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
