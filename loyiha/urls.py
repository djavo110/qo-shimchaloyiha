from django.urls import path
from .views import EmployeeStatisticsView, ClientStatisticsView, OrderStatisticsView

urlpatterns = [
    path("statistics/employee/", EmployeeStatisticsView.as_view()),          # barcha xodimlar
    path("statistics/employee/<int:pk>/", EmployeeStatisticsView.as_view()), # bitta xodim

    path("statistics/client/", ClientStatisticsView.as_view()),              # barcha mijozlar
    path("statistics/client/<int:pk>/", ClientStatisticsView.as_view()),     # bitta mijoz

    path("statistics/order/<int:pk>/", OrderStatisticsView.as_view()),       # bitta buyurtma
]
