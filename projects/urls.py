from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import UserViewSet, ProjectViewSet, TaskViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'projects', ProjectViewSet, basename='project')

app_name = 'projects'

urlpatterns = [
    path('', include(router.urls)),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('projects/<int:project_id>/task/create/', TaskViewSet.as_view({'post': 'create'}), name='task-create'),
    path('projects/<int:project_id>/task/', TaskViewSet.as_view({'get': 'list'}), name='task-list'),
    path('projects/<int:project_id>/task/<int:pk>/', TaskViewSet.as_view({'get': 'retrieve', 'patch': 'partial_update', 'put': 'update'}), name='task-detail'),
]
