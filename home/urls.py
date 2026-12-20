from django.urls import path, include
from home import views



urlpatterns = [
    path('', views.home, name='home'),
    path('aboutus/', views.aboutUs, name = "aboutUs"),
    path('admin-dashboard/', include('LRAdmin.urls')),
    path('logout/', views.customLogout, name='logout'),
    path("goodbye-messages/",views.goodbye_messages,name="goodbye_messages"),
    path('redirecting/<id>',views.promo_link, name="promo_link"),
    path('ajax/submit-feedback/', views.submit_feedback, name='submit_feedback'),
    path('ajax/submit-last-message/', views.submit_farewell_message, name='submit_lastmessage'),

]
