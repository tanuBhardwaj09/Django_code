
from django.contrib import admin
from django.urls import path
from mainApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.homePage),
    path('add/',views.addPage),
    path('update/<int:num>/',views.updatePage),
    path('delete/<int:num>/',views.deletePage),

]
