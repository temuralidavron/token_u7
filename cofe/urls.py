from django.urls import path, include
from rest_framework.routers import DefaultRouter

from cofe.views import MenuItemListAPIView, MenuItemCreateAPIView, MenuItemDetailAPIView, MenuItemUpdateAPIView, \
    MenuItemDeleteAPIView, MenuItemListCreateAPIView, MenuDetailUpdateDestroyAPIView, CategoryCreateAPIView, \
    CategoryDetailUpdateDestroyAPIView, category_list, category_detail, MenuItemModelViewSet

router=DefaultRouter()
router.register('menuitem', MenuItemModelViewSet)

urlpatterns=[
    path('',include(router.urls)),
    path("create/",MenuItemCreateAPIView.as_view()),
    path("list/",MenuItemListAPIView.as_view()),
    path("detail/<int:pk>/",MenuItemDetailAPIView.as_view()),
    path("update/<int:pk>/",MenuItemUpdateAPIView.as_view()),
    path("delete/<int:pk>/",MenuItemDeleteAPIView.as_view()),

    # crud 2 class
    path('create/list/menu/',MenuItemListCreateAPIView.as_view()),
    path('create/list/menu/<int:pk>/',MenuDetailUpdateDestroyAPIView.as_view()),

    # category crud
    path('cats/',CategoryCreateAPIView.as_view()),
    path('cats/<int:pk>/',CategoryDetailUpdateDestroyAPIView.as_view()),
    path('cat/',category_list),
    path('cat/<int:pk>/',category_detail),


]