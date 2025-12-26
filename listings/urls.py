from django.urls import path
from . import views
urlpatterns = [
    path('listings/',views.index,name='listings'),
    path('listings/<int:listing_id>',views.listing,name='listing'),
    path('listings/search/',views.search,name='search'),
    path('predict_price/',views.predict_price,name='predict_price'),
    
]
