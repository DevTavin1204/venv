from django.urls import path
from sensores.views import MotorCreateView, MotorListView, MotorUpdateView, MotorDeleteView, SensorCreateView, SensorListView, SensorUpdateView, SensorDeleteView, DadosSensorCreateView, DadosSensorListView, DadosSensorUpdateView, DadosSensorDeleteView, SensorMotorCreateView, SensorMotorListView, SensorMotorUpdateView, SensorMotorDeleteView 

urlpatterns = [
    path('motors/', MotorListView.as_view(), name='motor_list'),
    path('motors/create/', MotorCreateView.as_view(), name='motor_create'),
    path('motors/update/<int:pk>/', MotorUpdateView.as_view(), name='motor_update'),
    path('motors/delete/<int:pk>/', MotorDeleteView.as_view(), name='motor_delete'),
    path('sensors/', SensorListView.as_view(), name='sensor_list'),
    path('sensors/create/', SensorCreateView.as_view(), name='sensor_create'),
    path('sensors/update/<int:pk>/', SensorUpdateView.as_view(), name='sensor_update'),
    path('sensors/delete/<int:pk>/', SensorDeleteView.as_view(), name='sensor_delete'),
    path('dadossensores/', DadosSensorListView.as_view(), name='dadossensor_list'),
    path('dadossensores/create/', DadosSensorCreateView.as_view(), name='dadossensor_create'),
    path('dadossensores/update/<int:pk>/', DadosSensorUpdateView.as_view(), name='dadossensor_update'),
    path('dadossensores/delete/<int:pk>/', DadosSensorDeleteView.as_view(), name='dadossensor_delete'),
    path('sensormotors/', SensorMotorListView.as_view(), name='sensormotor_list'),
    path('sensormotors/create/', SensorMotorCreateView.as_view(), name='sensormotor_create'),
    path('sensormotors/update/<int:pk>/', SensorMotorUpdateView.as_view(), name='sensormotor_update'),
    path('sensormotors/delete/<int:pk>/', SensorMotorDeleteView.as_view(), name='sensormotor_delete'),
]