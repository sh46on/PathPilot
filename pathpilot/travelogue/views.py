from django.shortcuts import render
from django.http import HttpResponse  
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_protect
from django.http import HttpResponse
from travelogue.models import *       
from travelogue.forms import * 
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model
User = get_user_model() 




@csrf_protect
def register_view(request):
    if request.method == "POST":
        action = request.POST.get('action')

        if action == 'login':
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '').strip()

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('admin_home' if user.is_superuser else 'user_home')
            else:
                messages.error(request, "Invalid login credentials.")
                return render(request, 'registration.html')

        elif action == 'register':
            # Extract form fields
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            username = request.POST.get('username')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            district = request.POST.get('district')
            city = request.POST.get('city')
            password1 = request.POST.get('password1')
            password2 = request.POST.get('password2')

            if password1 != password2:
                messages.error(request, "Passwords do not match.")
                return render(request, 'registration.html')

            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists.")
                return render(request, 'registration.html')

            # Save the user (customize if using custom user model)
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name,
            )
            # Save additional fields if you're using a profile or custom user model

            # Example for extended model
            user.phone = phone
            user.district = district
            user.city = city
            user.save()

            messages.success(request, "Registration successful. You can now log in.")
            return HttpResponse("<script>window.alert('Account Created Successfully');window.location='/register/';</script>")

    return render(request, 'registration.html')




def logout_view(request):
    logout(request)
    return redirect('index')
from django.db.models import Avg
from .models import District, ExperienceVideos, ExperienceCategories, Gallery, Review_destination

def index(request):
    districts = District.objects.all()
    videos = ExperienceVideos.objects.all()
    categories = ExperienceCategories.objects.all()
    gallery = Gallery.objects.all()

    # Add avg_rating per district
    for district in districts:
        # Get all destinations in the district
        destinations = district.destination_set.all()
        
        # Get all reviews for those destinations
        reviews = Review_destination.objects.filter(destination__in=destinations)
        
        # Compute the average rating
        avg = reviews.aggregate(avg=Avg('rating'))['avg'] or 0
        district.avg_rating = round(avg, 2)

    return render(request, 'index.html', {
        'districts': districts,
        'videos': videos,
        'categories': categories,
        'gallery': gallery,
    })





#admin


def admin_home(request):
    details = User.objects.filter(is_superuser=False)
    return render(request, 'administrator/admin_home.html', {"details": details})

def add_place(request):
    if request.method == 'POST':
        state = request.POST.get('state')
        district = request.POST.get('district')
        description = request.POST.get('description')
        image = request.FILES.get('image') 
        latitude=request.POST.get('latitude')
        longitude=request.POST.get('longitude')

        District.objects.create(
            name=district,
            state=state,
            description=description,
            images=image,
            latitude=latitude,
            longitude=longitude
        )
        return redirect('admin_home')
    return redirect('admin_home')




def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id, is_superuser=False)
    user.delete()
    return redirect('admin_home')


def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id, is_superuser=False)
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone') 
        user.username = request.POST.get('username')
        user.save()
        return redirect('admin_home')

    return render(request, 'administrator/edit_user.html', {'user': user})


def revoke_user(request, user_id):
    user = get_object_or_404(User, id=user_id, is_superuser=False)
    user.is_active = False
    user.save()
    return redirect('admin_home')


def approve_user(request, user_id):
    user = get_object_or_404(User, id=user_id, is_superuser=False)
    user.is_active = True
    user.save()
    return redirect('admin_home')


def admin_viewplace(request):
    place = District.objects.all()
    return render(request,'administrator/admin_viewplace.html',{"place":place})



def edit_place(request, pk):
    place = get_object_or_404(District, pk=pk)
    if request.method == 'POST':
        form = DistrictForm(request.POST, request.FILES, instance=place)
        if form.is_valid():
            form.save()
            return redirect('admin_viewplace')
    else:
        form = DistrictForm(instance=place)
    return render(request, 'administrator/edit_place.html', {'form': form})


def remove_place(request, pk):
    place = get_object_or_404(District, pk=pk)
    place.delete()
    return redirect('admin_viewplace')

def add_restaurant(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        location = request.POST.get('location')
        price_range = request.POST.get('price_range')
        contact_info = request.POST.get('contact_info')
        image = request.FILES.get('image')
        destination_id = request.POST.get('destination')
        district_id = request.POST.get('district')
        accommodation_type = request.POST.get('accommodation_type')
        latitude=request.POST.get('latitude')
        longitude=request.POST.get('longitude')
        print(latitude,longitude)

        destination = Destination.objects.get(id=destination_id)
        district = District.objects.get(id=district_id)

        Accommodation.objects.create(
            name=name,
            location=location,
            price_range=price_range,
            contact_info=contact_info,
            image=image,
            destination=destination,
            district=district,
            accommodation_type = accommodation_type,
            latitude=latitude,
            longitude=longitude,
        )
        return HttpResponse("<script>window.alert('Destination Added Successfully');window.location='/add_restaurant/';</script>")
    return render(request, 'administrator/add_restaurants.html', {
        'destinations': Destination.objects.all(),
        'districts': District.objects.all(),
        'restaurants': Accommodation.objects.all()
    })



def add_destination(request):
    if request.method == 'POST':
        district_id = request.POST.get('districts')
        location = request.POST.get('location')
        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        latitude=request.POST.get('latitude')
        longitude=request.POST.get('longitude')

        district = District.objects.get(id=district_id)

        Destination.objects.create(
            district=district,
            location=location,
            name=name,
            category=category,
            description=description,
            image=image,
            longitude=longitude,
            latitude=latitude,
        )
        return HttpResponse("<script>window.alert('Destination Added Successfully');window.location='/add_destination/';</script>")
    else:
        return render(request, 'administrator/add_destination.html', {
        'destinations': Destination.objects.filter(mapurl__isnull=True),
        'districts': District.objects.all()
    })


def upload_videos(request):
    if request.method == 'POST':
        video = request.FILES.get('video')
        title = request.POST.get('title')
        description = request.POST.get('description')

        ExperienceVideos.objects.create(
            video=video,
            title=title,
            description=description
        )
        return HttpResponse("<script>window.alert('Video Uploaded Successfully');window.location='/admin_home/';</script>")
    return render(request, 'administrator/upload_videos.html', {
        'videos': ExperienceVideos.objects.all()
    })


from django.shortcuts import render, HttpResponse
from .models import ExperienceCategories, District, Destination

def add_experience_category(request):
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('name')
        description = request.POST.get('description')
        category_type = request.POST.get('category_type')
        image = request.FILES.get('image')

        # Get multiple selected IDs and filter out empty ones
        district_ids = [id for id in request.POST.getlist('districts') if id.strip()]
        destination_ids = [id for id in request.POST.getlist('destinations') if id.strip()]


        # Create the experience category only if both are selected
        category = ExperienceCategories.objects.create(
            name=name,
            description=description,
            category_type=category_type,
            image=image,
        )

        # Set M2M relationships
        category.districts.set(District.objects.filter(id__in=district_ids))
        category.destinations.set(Destination.objects.filter(id__in=destination_ids))

        return HttpResponse("<script>window.alert('Experience Category Added Successfully');window.location='/admin_home/';</script>")

    # GET request - show the form
    return render(request, 'administrator/add_experience_category.html', {
        'categories': ExperienceCategories.objects.all().prefetch_related('districts', 'destinations'),
        'districts': District.objects.all(),
        'destinations': Destination.objects.all(),
        'category_types': ExperienceCategories._meta.get_field('category_type').choices
    })



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import ExperienceCategories, District, Destination

def edit_experience_category(request, pk):
    category = get_object_or_404(ExperienceCategories, pk=pk)
    districts = District.objects.all()
    destinations = Destination.objects.all()
    
    if request.method == 'POST':
        # Update the category with form data
        category.name = request.POST.get('name')
        category.description = request.POST.get('description')
        category.category_type = request.POST.get('category_type')
        
        # Handle image upload
        if 'image' in request.FILES:
            category.image = request.FILES['image']
        
        # Save the category first to get the ID
        category.save()
        
        # Update many-to-many relationships
        district_ids = request.POST.getlist('districts')
        destination_ids = request.POST.getlist('destinations')
        
        category.districts.set(district_ids)
        category.destinations.set(destination_ids)
        
        messages.success(request, 'Category updated successfully!')
        return redirect('admin_home')  # Adjust this to your actual dashboard URL name
        
    context = {
        'category': category,
        'districts': districts,
        'destinations': destinations,
        'category_types': ExperienceCategories._meta.get_field('category_type').choices,
    }
    return render(request, 'administrator/edit_experience_category.html', context)


def delete_experience_category(request, pk):
    category = get_object_or_404(ExperienceCategories, pk=pk)

    category.delete()
    messages.success(request, 'Category deleted successfully!')
    return redirect('add_experience_category') 


def edit_experience_video(request, pk):
    video = get_object_or_404(ExperienceVideos, pk=pk)
    
    if request.method == 'POST':
        video.title = request.POST.get('title')
        video.description = request.POST.get('description')
        
        if 'video' in request.FILES:
            video.video = request.FILES['video']
        
        video.save()
        messages.success(request, 'Video updated successfully!')
        return redirect('upload_videos')
    
    return render(request, 'administrator/edit_video.html', {'video': video})

def delete_experience_video(request, pk):
    video = get_object_or_404(ExperienceVideos, pk=pk)
    video.delete()
    messages.success(request, 'Video deleted successfully!')
    return redirect('upload_videos')



def edit_restaurant(request, pk):
    restaurant = get_object_or_404(Accommodation, pk=pk)
    destinations = Destination.objects.all()
    districts = District.objects.all()
    
    if request.method == 'POST':
        try:
            restaurant.name = request.POST.get('name')
            restaurant.accommodation_type = request.POST.get('accommodation_type')
            restaurant.location = request.POST.get('location')
            restaurant.price_range = request.POST.get('price_range')
            restaurant.contact_info = request.POST.get('contact_info')
            restaurant.destination_id = request.POST.get('destination')
            restaurant.district_id = request.POST.get('district')
            
            if 'image' in request.FILES:
                restaurant.image = request.FILES['image']
            
            restaurant.save()
            messages.success(request, 'Restaurant updated successfully!')
            return redirect('administrator:restaurant_management')
        except Exception as e:
            messages.error(request, f'Error updating restaurant: {str(e)}')
            return redirect('edit_restaurant', pk=pk)
    
    return render(request, 'administrator/edit_restaurant.html', {
        'restaurant': restaurant,
        'destinations': destinations,
        'districts': districts,
        'price_ranges': ['500', '2000', '10000', '50000'],
        'accommodation_types': ['Fine Dining', 'Casual Dining', 'Traditional', 'Fast Food', 'Cafe']
    })

def delete_restaurant(request, pk):
    restaurant = get_object_or_404(Accommodation, pk=pk)
    
    try:
        restaurant.delete()
        messages.success(request, 'Restaurant deleted successfully!')
    except Exception as e:
        messages.error(request, f'Error deleting restaurant: {str(e)}')

    return redirect('add_restaurant')




from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

def cancel_booking_restaurant(request, booking_id):
    print('>>>>>', booking_id)
    booking = get_object_or_404(RestaurantBookings, id=booking_id)
    print('>>>>>', booking)

    if not booking.is_booked:
        messages.warning(request, 'Booking is already cancelled.')
        return redirect('/all_bookings/')

    try:
        booking.is_booked = False
        booking.save()

        messages.success(request, 'Booking cancelled successfully!')

        send_mail(
            subject='Booking Has Been Cancelled',
            message=f'Dear {booking.user.first_name},\n\nYour booking at {booking.restaurant_name} on {booking.booking_date.strftime("%Y-%m-%d %H:%M")} has been cancelled. Please try again or choose a different date.\n\nThank you. \n\nBest regards,\nPathPilot Team',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[booking.user.email],
            fail_silently=False,
        )
        return redirect('/all_bookings/')

    except Exception as e:
        print('>>>> Email error:', str(e))
        messages.error(request, f'Error cancelling booking: {str(e)}')

    return redirect('/all_bookings/')
 



from django.contrib.auth.decorators import login_required

@login_required
def approve_booking_restaurant(request, booking_id):
    booking = get_object_or_404(RestaurantBookings, id=booking_id)

    if booking.is_booked:
        messages.warning(request, 'Booking is already approved.')
        return redirect('/all_bookings/')

    try:
        booking.is_booked = True
        booking.save()

        messages.success(request, 'Booking approved successfully!')

        # Optional: Send email notification
        send_mail(
            subject='Your Booking Has Been Approved',
            message=f'Dear {booking.user.first_name},\n\nYour booking at {booking.restaurant_name} on {booking.booking_date.strftime("%Y-%m-%d %H:%M")} has been approved.\n\nThank you.\n\nBest regards,\nPathPilot Team',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[booking.user.email],
            fail_silently=False,
        )

    except Exception as e:
        print('>>>> Email error:', str(e))
        messages.error(request, f'Error approving booking: {str(e)}')

    return redirect('/all_bookings/')






from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Destination, District

def edit_destination(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    districts = District.objects.all()
    
    if request.method == 'POST': 
        try:
            destination.name = request.POST.get('name')
            destination.location = request.POST.get('location')
            destination.category = request.POST.get('category')
            destination.description = request.POST.get('description')
            destination.district_id = request.POST.get('district')

            if 'mapurl' in request.POST:
                destination.mapurl = request.POST.get('mapurl')
            else:
                destination.mapurl = None
            if 'latitude' in request.POST and 'longitude' in request.POST:
                destination.latitude = request.POST.get('latitude')
                destination.longitude = request.POST.get('longitude')
            else:
                destination.latitude = None
                destination.longitude = None


            if 'image' in request.FILES:
                destination.image = request.FILES['image']
            
            destination.save()
            messages.success(request, 'Destination updated successfully!')
            return redirect('add_destination')  # Adjust to your destination list URL name
        except Exception as e:
            messages.error(request, f'Error updating destination: {str(e)}')
            return redirect('add_destination', pk=pk)
        
    default_lat = destination.latitude if destination.latitude else 27.7172
    default_lon = destination.longitude if destination.longitude else 85.3240
    
    return render(request, 'administrator/edit_destination.html', {
        'destination': destination,
        'districts': districts,
        'categories': ExperienceCategories.objects.all(),
        'default_lat': default_lat,
        'default_lon': default_lon,
    })

def delete_destination(request, pk):
    destination = get_object_or_404(Destination, pk=pk)

    try:
        destination.delete()
        messages.success(request, 'Destination deleted successfully!')
    except Exception as e:
        messages.error(request, f'Error deleting destination: {str(e)}')
    
    return redirect('add_destination')  # Adjust to your destination list URL name




from django.shortcuts import render
from .models import RestaurantBookings, Journey

def all_bookings(request):
    # Get all restaurant bookings
    restaurant_bookings = RestaurantBookings.objects.all().order_by('-booking_date')
    
    # Get all journey bookings
    journey_bookings = Journey.objects.all().order_by('-start_date')
    
    context = {
        'bookings': restaurant_bookings,
        'journey': journey_bookings
    }
    return render(request, 'administrator/bookings.html', context)



def view_all_feedbacks(request):
    # Fetch all feedbacks from both models
    destination_feedbacks = Review_destination.objects.all()
    accommodation_feedbacks = Review_accomodation.objects.all()

    context = {
        'destination_feedbacks': destination_feedbacks,
        'accommodation_feedbacks': accommodation_feedbacks
    }
    return render(request, 'administrator/view_feedbacks.html', context)


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LocalIssueForm  

@login_required
def local_issue_view(request):
    # View all issues
    issues = LocalIssues.objects.all().order_by('-created_at')
    
    # Handle delete action
    if request.method == 'POST' and 'delete_id' in request.POST:
        issue_id = request.POST.get('delete_id')
        issue = get_object_or_404(LocalIssues, id=issue_id, user=request.user)
        issue.delete()
        messages.success(request, 'Issue deleted successfully!')
        return redirect('local_issue_view')
    

    return render(request, 'administrator/local_issues.html', {
        'issues': issues,
    })




#user
def user_home(request):
    districts = District.objects.all()
    return render(request, 'user/user_home.html', {'districts': districts})


def district_view(request,id):
    district = District.objects.get(id = id)
    destinations = Destination.objects.filter(district=district, mapurl__isnull=True)
    accommodations = Accommodation.objects.filter(district=district)
    local= Destination.objects.filter(district=district,mapurl__isnull=False)

    return render(request, 'user/district_view.html', {
        'district': district,
        'destinations': destinations,
        'accommodations': accommodations,
        'local_places': local,
        'local_issues':LocalIssues.objects.filter(district=district),
    })


from django.shortcuts import render
from .models import District, Destination

def mapview(request):
    # Get districts and destinations with valid coordinates
    districts = District.objects.filter(
        latitude__isnull=False, 
        longitude__isnull=False
    ).order_by('name')
    
    destinations = Destination.objects.filter(
        latitude__isnull=False,
        longitude__isnull=False
    ).select_related('district')
    
    # Get unique, non-empty categories sorted alphabetically
    categories = sorted(
        destinations.exclude(category__isnull=True)
                   .exclude(category='')
                   .values_list('category', flat=True)
                   .distinct(),
        key=lambda x: x.lower()
    )
    
    context = {
        'districts': districts,
        'destinations': destinations,
        'categories': categories,
    }
    return render(request, 'map.html', context)

def destination_detail(request, destination_id):
    destination = get_object_or_404(Destination, id=destination_id)
    accommodations = destination.accommodations.all() 
    reviews = destination.reviews_destination.all()
    
    context = {
        'destination': destination,
        'accommodations': accommodations,
        'reviews': reviews,
    }
    return render(request, 'destination_detail.html', context)


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PhotoForm
from .models import Gallery

@login_required
def gallery_view(request):
    photos = Gallery.objects.all()
    
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('gallery')  
    else:
        form = PhotoForm()
    
    return render(request, 'administrator/gallery.html', {
        'photos': photos,
        'form': form
    })


def restaurant_booking(request,id):
    if request.method == 'POST':
        restaurant_name = Accommodation.objects.get(id=id)
        booking_date = request.POST.get('booking_date')
        number_of_people = request.POST.get('number_of_people')
        contact_info = request.POST.get('contact_info')
        special_requests = request.POST.get('special_requests')

        RestaurantBookings.objects.create(
            user=request.user,
            restaurant_name=restaurant_name,
            booking_date=booking_date,
            number_of_people=number_of_people,
            contact_info=contact_info,
            special_requests=special_requests,
            is_booked = True
        )
        return HttpResponse("<script>window.alert('Booking Successful');window.location='/user_home/';</script>")
    return render(request, 'user/restaurant_booking.html')



def view_bookings(request):
    bookings = RestaurantBookings.objects.filter(user=request.user, is_booked=True)
    return render(request, 'user/view_bookings.html', {'bookings': bookings})

def previous_booking(request):
    previous_bookings = RestaurantBookings.objects.filter(user=request.user)
    return render(request, 'user/previous_bookings.html', {'previous_bookings': previous_bookings})


from django.shortcuts import render, get_object_or_404, redirect
from .models import RestaurantBookings
from django.contrib.auth.decorators import login_required
from django.db.models import Count

@login_required
def edit_booking(request, id):
    booking = get_object_or_404(RestaurantBookings, id=id, user=request.user)

    if request.method == 'POST':
        booking.restaurant_name = request.POST.get('restaurant_name')
        booking.booking_date = request.POST.get('booking_date')
        booking.number_of_people = request.POST.get('number_of_people')
        booking.contact_info = request.POST.get('contact_info')
        booking.special_requests = request.POST.get('special_requests')
        booking.save()
        return redirect('view_bookings')

    return render(request, 'user/edit_booking.html', {'booking': booking})

@login_required
def cancel_booking(request, id):
    booking = get_object_or_404(RestaurantBookings, id=id, user=request.user)
    booking.delete()
    return redirect('view_bookings')


from django.db.models import Count
from .models import Destination

def destinations_view(request):
    most_visited = Destination.objects.annotate(
        feedback_count=Count('reviews_destination')  # Correct related name
    ).order_by('-feedback_count')[:3]

    destinations = Destination.objects.all()

    return render(request, 'user/destinations.html', {
        'most_visited': most_visited,
        'destinations': destinations
    })


def activities_view(request):

    categories = ExperienceCategories.objects.all()
    return render(request, 'user/activities.html',{'categories':categories})




from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Review_destination, Review_accomodation

@login_required
def view_feedbacks(request):
    feedback_type = request.GET.get('type', 'destination')  # default to destination
    if feedback_type == 'accommodation':
        feedbacks = Review_accomodation.objects.filter(user=request.user)
    else:
        feedbacks = Review_destination.objects.filter(user=request.user)

    return render(request, 'user/view_feedbacks.html', {
        'feedbacks': feedbacks,
        'type': feedback_type
    })



from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Accommodation, Review_accomodation

@login_required
def accommodation_feedback(request, accommodation_id):
    accommodation = get_object_or_404(Accommodation, id=accommodation_id)
    feedbacks = accommodation.reviews_accomodation.all()

    if request.method == 'POST':
        rating = int(request.POST.get('rating'))
        comment = request.POST.get('comment')

        # Prevent duplicate submissions (optional)
        existing = Review_accomodation.objects.filter(user=request.user, accomodation=accommodation).first()
        if not existing:
            Review_accomodation.objects.create(
                user=request.user,
                accomodation=accommodation,
                rating=rating,
                comment=comment
            )
        return redirect('accommodation_feedback', accommodation_id=accommodation.id)

    return render(request, 'user/accommodation_feedback.html', {
        'accommodation': accommodation,
        'feedbacks': feedbacks,
    })



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Journey, Destination

@login_required
def book_journey(request,destination_id):
    destinations = Destination.objects.all()

    if request.method == 'POST':
        destination_id = Destination.objects.get(id=destination_id)
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        notes = request.POST.get('notes')

        # destination = get_object_or_404(Destination, id=destination_id)

        Journey.objects.create( 
            user=request.user,
            destination=destination_id,
            start_date=start_date,
            end_date=end_date,
            notes=notes
        )
        return redirect('view_journeys')

    return render(request, 'user/journey_booking.html', {'destinations': destinations})


@login_required
def view_journeys(request):
    journeys = Journey.objects.filter(user=request.user)
    return render(request, 'user/view_journeys.html', {'journeys': journeys})



from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Destination, Review_destination

@login_required
def destination_feedback(request, destination_id):
    destination = get_object_or_404(Destination, id=destination_id)
    feedbacks = destination.reviews_destination.all()

    if request.method == 'POST':
        rating = int(request.POST.get('rating'))
        comment = request.POST.get('comment')

        # Prevent duplicate submission (optional)
        existing = Review_destination.objects.filter(user=request.user, destination=destination).first()
        if not existing:
            Review_destination.objects.create(
                user=request.user,
                destination=destination,
                rating=rating,
                comment=comment
            )
        return redirect('destination_feedback', destination_id=destination.id)

    return render(request, 'user/destination_feedback.html', {
        'destination': destination,
        'feedbacks': feedbacks
    })




def district_view_public(request,id):
    district = District.objects.get(id = id)
    destinations = Destination.objects.filter(district=district)
    accommodations = Accommodation.objects.filter(district=district)
    local_places = destinations.filter(mapurl__isnull=False)

    return render(request, 'district_view_public.html', {
        'district': district,
        'destinations': destinations,
        'accommodations': accommodations,
        'local_places': local_places,
        'local_issues':LocalIssues.objects.filter(district=district),
    })




def view_destinations(request,id):
    destinations = Destination.objects.filter(id=id)
    accommodations = Accommodation.objects.filter(destination__in=destinations)
    view_feedbacks = Review_destination.objects.filter(destination__in=destinations)

    return render(request, 'user/destination_view.html', {
        'destinations': destinations,
        'accommodations': accommodations,
        'view_feedbacks': view_feedbacks
    })












from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import LocalIssues
from .forms import LocalIssueForm

def local_issues_list(request):
    issues = LocalIssues.objects.all()
    districts = District.objects.all()  # Make sure this exists
    return render(request, 'user/local_issues.html', {
        'issues': issues,
        'districts': districts
    })

@login_required
def local_issue_create(request):
    if request.method == 'POST':
        form = LocalIssueForm(request.POST)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.created_by = request.user
            issue.save()
            return redirect(reverse_lazy('local_issues_list'))
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'errors': form.errors}, status=400)
            # For non-AJAX requests, you might want to handle differently
            return render(request, 'user/local_issues.html', {
                'form': form,
                'issues': LocalIssues.objects.all(),
                'districts':District.objects.all()
            })
    return redirect(reverse_lazy('local_issues_list'))

@login_required
def local_issue_update(request, pk):
    issue = get_object_or_404(LocalIssues, pk=pk)
    if request.method == 'POST':
        form = LocalIssueForm(request.POST, instance=issue)
        if form.is_valid():
            form.save()
            return redirect(reverse_lazy('local_issues_list'))
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'errors': form.errors}, status=400)
            # For non-AJAX requests
            return render(request, 'user/local_issues.html', {
                'form': form,
                'issues': LocalIssues.objects.all()
            })
    return redirect(reverse_lazy('local_issues_list'))

@login_required
def local_issue_delete(request, pk):
    issue = get_object_or_404(LocalIssues, pk=pk)
    if request.method == 'POST':    
        issue.delete()
        return redirect(reverse_lazy('local_issues_list'))
    return redirect(reverse_lazy('local_issues_list'))



from django.shortcuts import render
from .models import ExperienceCategories, District, Destination

def experience_category_detail(request, category_id):
    category = ExperienceCategories.objects.filter(id=category_id)
    districts = District.objects.filter(id__in=category.values_list('districts', flat=True))
    destinations = Destination.objects.filter(district__in=districts)

    context = {
        'category': category,
        'districts': districts,
        'destinations': destinations,
    }
    return render(request, 'experience_category_detail.html', context)


from django.shortcuts import render, get_object_or_404
from .models import ExperienceCategories, District, Destination

def experience_category_detail_user(request, category_id):
    category = get_object_or_404(ExperienceCategories, id=category_id)
    districts = District.objects.filter(id__in=category.districts.values_list('id', flat=True))
    destinations = Destination.objects.filter(district__in=districts)

    context = {
        'category': category,
        'districts': districts,
        'destinations': destinations,
    }
    return render(request, 'user/user_experience_categories.html', context)


from django.http import JsonResponse
from travelogue.models import District, Destination
from django.db.models import Q

def search_data(request):
    query = request.GET.get('query', '').strip()
    if not query:
        return JsonResponse([], safe=False)

    district_qs = District.objects.filter(name__icontains=query)
    destination_qs = Destination.objects.filter(name__icontains=query)

    districts = [
        {'id': d.id, 'name': d.name, 'type': 'district'}
        for d in district_qs
    ]
    destinations = [
        {'id': d.id, 'name': d.name, 'type': 'destination'}
        for d in destination_qs
    ]

    return JsonResponse(districts + destinations, safe=False)





























def local_places(request):
    if request.method == 'POST':
        district_id = request.POST.get('districts')
        location = request.POST.get('location')
        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        mapurl=request.POST.get('mapurl')

        district = District.objects.get(id=district_id)

        Destination.objects.create(
            district=district,
            location=location,
            name=name,
            category=category,
            description=description,
            image=image,
            mapurl=mapurl,
        )
        return HttpResponse("<script>window.alert('Local Destination Added Successfully');window.location='/local_places/';</script>")
    else:
        return render(request, 'administrator/local_places.html', {
        'destinations': Destination.objects.filter(mapurl__isnull=False),
        'districts': District.objects.all()
    })



