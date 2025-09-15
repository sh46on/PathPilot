"""
URL configuration for pathpilot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from travelogue import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index, name='index'),
    path('register/',views.register_view, name='register'),
    path('logout/',views.logout_view, name='logout'),
    path('mapview/',views.mapview, name='mapview'),


    #admin
    path('admin_home/',views.admin_home, name='admin_home'),
    path('administrator/add-place/', views.add_place, name='add_place'),
    path('administrator/delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('administrator/edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('administrator/revoke-user/<int:user_id>/', views.revoke_user, name='revoke_user'),
    path('administrator/approve-user/<int:user_id>/', views.approve_user, name='approve_user'),
    path('admin_viewplace/', views.admin_viewplace, name='admin_viewplace'),
    path('edit/<int:pk>/', views.edit_place, name='edit_place'),
    path('remove/<int:pk>/', views.remove_place, name='remove_place'),
    path('add_restaurant/', views.add_restaurant, name='add_restaurant'),
    path('restaurants/edit/<int:pk>/', views.edit_restaurant, name='edit_restaurant'),
    path('restaurants/delete/<int:pk>/', views.delete_restaurant, name='delete_restaurant'),
    path('add_destination/', views.add_destination, name='add_destination'),
    path('destinations/edit/<int:pk>/', views.edit_destination, name='edit_destination'),
    path('destinations/delete/<int:pk>/', views.delete_destination, name='delete_destination'),
    path('upload_videos/', views.upload_videos, name='upload_videos'),
    path('experience-videos/edit/<int:pk>/', views.edit_experience_video, name='edit_experience_video'),
    path('experience-videos/delete/<int:pk>/', views.delete_experience_video, name='delete_experience_video'),
    path('all_bookings/', views.all_bookings, name='all_bookings'),
    path('add_experience_category/', views.add_experience_category, name='add_experience_category'),
    path('experience-category/edit/<int:pk>/', views.edit_experience_category, name='edit_experience_category'),
    path('experience-category/delete/<int:pk>/', views.delete_experience_category, name='delete_experience_category'),
    path('view_all_feedbacks', views.view_all_feedbacks, name='view_all_feedbacks'),

    path('local-issues/', views.local_issue_view, name='local_issue_view'),
    path('cancel_booking_restaurant/<int:booking_id>/', views.cancel_booking_restaurant, name='cancel_booking_restaurant'),
    path('approve_booking/<int:booking_id>/', views.approve_booking_restaurant, name='approve_booking_restaurant'),



    #user
    path('user_home/',views.user_home, name='user_home'),
    path('district_view/<int:id>/',views.district_view, name='district_view'),
    path('restaurant_booking/<int:id>/',views.restaurant_booking, name='restaurant_booking'),
    path('view_bookings/',views.view_bookings, name='view_bookings'),
    path('edit_booking/<int:id>/', views.edit_booking, name='edit_booking'),
    path('cancel_booking/<int:id>/', views.cancel_booking, name='cancel_booking'),
    path('destinations_view', views.destinations_view, name='destinations_view'),
    path('activities_view', views.activities_view, name='activities_view'),
    path('my_feedbacks/', views.view_feedbacks, name='view_feedbacks'),
    path('feedback/accommodation/<int:accommodation_id>/', views.accommodation_feedback, name='accommodation_feedback'),
    path('journey/book/<int:destination_id>/', views.book_journey, name='book_journey'),
    path('journey/view/', views.view_journeys, name='view_journeys'),
    path('feedback/destination/<int:destination_id>/', views.destination_feedback, name='destination_feedback'),
    path('view_destinations/<int:id>/', views.view_destinations, name='view_destinations'),
    path('experience_category_detail_user/<int:category_id>/', views.experience_category_detail_user, name='experience_category_detail_user'),



#index
    path('district_view_public/<int:id>/', views.district_view_public, name='district_view_public'),
    path('destination/<int:destination_id>/', views.destination_detail, name='destination_detail'),
    path('gallery/', views.gallery_view, name='gallery'),





    path('local_issues_list/', views.local_issues_list, name='local_issues_list'),
    path('create/', views.local_issue_create, name='local_issue_create'),
    path('local-issues/<int:pk>/update/', views.local_issue_update, name='local_issue_update'),
    path('local-issues/<int:pk>/delete/', views.local_issue_delete, name='local_issue_delete'),
    path('experience/<int:category_id>/', views.experience_category_detail, name='experience_category_detail'),



    path('search-data/', views.search_data, name='search_data'),
  






    path('local_places/', views.local_places, name='local_places'),

    ]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)