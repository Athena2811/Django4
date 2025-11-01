from django.contrib import admin
from django.urls import path
from app4 import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('main',views.main_page,name='main'),
    path('about',views.about_page,name='about'),
    path('register',views.register_page,name='register'),
    path('login',views.login_page,name='login'),
    path('userhome',views.user_home,name='userhome'),
    path('profile',views.profile_page,name='profile'),
    path('logout',views.log_out,name='logout')
]
if settings.DEBUG:
    urlpatterns +=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

