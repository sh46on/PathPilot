from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import User, Destination, Accommodation, Review_accomodation, Review_destination
from django.contrib.auth.admin import UserAdmin

admin.site.register(User, UserAdmin)
admin.site.register(Destination)
admin.site.register(Accommodation)
admin.site.register(Review_accomodation)
admin.site.register(Review_destination)
