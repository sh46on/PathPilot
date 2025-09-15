from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings  


class User(AbstractUser):
    phone = models.IntegerField(blank=True, null=True)
    district = models.CharField(max_length=30, blank=True, null=True)
    city = models.CharField(max_length=30, blank=True, null=True)

    def __str__(self):
        return self.username


class District(models.Model):
    name = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    images = models.ImageField(upload_to='districts/')
    description = models.CharField(max_length=255,blank=True,null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    def __str__(self):
        return self.name



# --- DESTINATION MODEL ---
class Destination(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE, blank=True, null=True)
    location = models.CharField(max_length=200)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/')
    added_on = models.DateTimeField(auto_now_add=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    mapurl=models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.name


# --- ACCOMMODATION MODEL ---
class Accommodation(models.Model):
    ACCOM_TYPE_CHOICES = [
        ('hotel', 'Hotel'),
        ('homestay', 'Homestay'),
        ('resort', 'Resort'),
    ]

    name = models.CharField(max_length=200)
    accommodation_type = models.CharField(max_length=20, choices=ACCOM_TYPE_CHOICES)
    location = models.CharField(max_length=200)
    price_range = models.CharField(max_length=100)
    contact_info = models.CharField(max_length=100)
    image = models.ImageField(upload_to='accommodations/')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='accommodations')
    district = models.ForeignKey(District, on_delete=models.CASCADE, blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.accommodation_type})"


# --- REVIEW & RATING MODEL ---
class Review_destination(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='reviews_destination')
    rating = models.IntegerField() 
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.destination.name} ({self.rating})"


class Review_accomodation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    accomodation = models.ForeignKey(Accommodation, on_delete=models.CASCADE, related_name='reviews_accomodation')
    rating = models.IntegerField() 
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.accomodation.name} ({self.rating})"


from django.shortcuts import reverse
class LocalIssues(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.content[:50]}... - {self.district.name}"

    def get_absolute_url(self):
        return reverse('local_issue_detail', kwargs={'pk': self.pk})



class RestaurantBookings(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    restaurant_name = models.ForeignKey(Accommodation, on_delete=models.CASCADE, related_name='restaurant_bookings')
    booking_date = models.DateTimeField()
    is_booked = models.BooleanField(default=False)
    number_of_people = models.IntegerField()
    contact_info = models.CharField(max_length=100)
    special_requests = models.TextField(blank=True, null=True)
    is_booked = models.BooleanField(default=True, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.restaurant_name} ({self.booking_date})"
    

class Journey(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.destination.name} ({self.start_date} to {self.end_date})"
    



class ExperienceCategories(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    category_type = models.CharField(max_length=50, choices=[
        ('adventure', 'Adventure'),
        ('cultural', 'Cultural'),
        ('historical', 'Historical'),
        ('hill stations', 'Hill Stations'),
        ('beach', 'Beach'),
        ('ayurveda', 'Ayurveda'),
        ('backwater', 'Backwater'),
        ('festival', 'Festival'),
    ])
    image = models.ImageField(upload_to='experience_categories/', blank=True, null=True)
    districts = models.ManyToManyField(District, related_name='experience_categories', null=True, blank=True)
    destinations = models.ManyToManyField(Destination, related_name='experience_categories', null=True, blank=True)

    def __str__(self):
        return self.name
    

class ExperienceVideos(models.Model):
    title = models.CharField(max_length=200)
    video = models.FileField(upload_to='experience_videos/')
    description = models.TextField(blank=True, null=True)
  
    def __str__(self):
        return self.title
    




from django.db import models
# from django.contrib.auth.models import User

class Gallery(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='photos/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)  # Added owner field
    
    def __str__(self):
        return self.title