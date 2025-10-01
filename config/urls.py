from django.contrib import admin
from django.urls import path, include
from quizzes.views import api_root
from quizzes.urls import router

urlpatterns = [
    path('api-root/', api_root, name='api-root'),
    path('api/v1/', include(router.urls)),
]