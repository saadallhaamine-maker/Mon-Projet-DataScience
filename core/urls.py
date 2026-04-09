from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Cette ligne est le "pont" vers ton application predictor
    path('analyser-donnees/', include('predictor.urls')), 
]


