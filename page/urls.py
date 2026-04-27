from django.urls import path
from . import views
urlpatterns = [
    path('add/', views.Create, name='create'),
    path('',views.Read,name='read'),
    path('detail/<int:pk>/',views.detail,name='detail'),
    path('edit/<int:pk>/',views.edit,name='edit'),
    path('delete/<int:pk>/',views.delete,name='delete')
]
