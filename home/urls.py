from django.urls import path

from .views import (post_list_views, create_list_views,
                    delete_list_views, update_list_views)

urlpatterns = [
    path('', post_list_views, name='posts'),
    path('create/', create_list_views, name='create-post'),
    path('delete/<int:id>/', delete_list_views, name='delete-post'),
    path('update/<int:id>/', update_list_views, name='update-post')
]   
