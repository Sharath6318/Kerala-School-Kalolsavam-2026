"""
URL configuration for school_kalolsavam_2026 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from kalolsavam.views import StagesView,ProgramsView,ParticipantsView,SeheduleView,ResultView,PointTableView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('stages/', StagesView.as_view()),
    path('programs/', ProgramsView.as_view()),
    path('participants/', ParticipantsView.as_view()),
    path('sechedule/', SeheduleView.as_view()),
    path('result/', ResultView.as_view()),
    path('pointtable/', PointTableView.as_view()),
]
