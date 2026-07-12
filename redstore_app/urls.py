from django.urls import path
from . import views
urlpatterns = [
    path('',views.dress_view),
    path('one/<int:pk>',views.one_dress_view),
    path('post',views.post_dress),
    path('update/<int:pk>',views.update_dress),
    path('update_one/<int:pk>',views.update_one),
    path('delete/<int:pk>',views.Delete),
]