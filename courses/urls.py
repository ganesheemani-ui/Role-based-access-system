from django.urls import path
from courses import views
urlpatterns = [
    path('api/v1/courses/',views.SubscribedViews.as_view()),
    path('api/v1/courses/<int:pk>/',views.CourseViews.as_view())
]
