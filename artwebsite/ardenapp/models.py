from django.db import models

# Create your models here. Models are the equivalent of Database tables.
# https://www.geeksforgeeks.org/python/django-models/
# These tables will be available in the admin page of the django site. 

""" 
Django Class representing the attributes of each individual art piece.

Each art piece, regardless of form, will contain:
- image (bytes) : A .jpg of the piece itself.
- title (String) : The name of the piece
- dim (String) : Freeform text representing the dimensions of the physical piece.
- mat (String) : Text categories representing the material of the piece.
    e.g. Acrylic/Ceramic/Watercolor/Pencil/Mixed Media
- price (Double) : 2-digit number representing the price of the piece.
    Can be null in the event that the piece is not for sale.
- isSold (Boolean) : flag indicating whether or not I've sold this piece.
    e.g. If price is not null && isSold is false, then the piece should display in the shop. 
- bio (String) : text description of the piece itself in my own words. 
    To display on the screen that appears when users click on a piece. 
""" 
class ArtPiece(models.Model):
    image = models.ImageField(upload_to='images/')
    title = models.CharField(max_length=200)
    dim = models.CharField(max_length=200)
    mat = models.CharField(choices= [
                        ("acrylic", "Acrylic"), 
                        ("ceramic", "Ceramic"),
                        ("watercolor", "Watercolor"),
                        ("pencil", "Pencil"),
                        ("mixedMedia", "Mixed Media")])
    price = models.DecimalField(max_digits = 6, decimal_places=2, blank=True)
    isSold = models.BooleanField(default=False)
    bio = models.TextField()

    def __str__(self):
        return f"\"{self.title}\", {self.dim}" #trying to make it return a string
