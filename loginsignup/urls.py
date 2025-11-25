from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.login_signup_view, name='login_signup'),
    path('feed/', include('feed.urls'), name='feed_page'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)