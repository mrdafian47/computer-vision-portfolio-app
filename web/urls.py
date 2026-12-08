from django.urls import path

from . import views

app_name = "web"

urlpatterns = [
    path("", views.index, name="index"),
    path(
        "category/<slug:category_slug>/",
        views.category_detail,
        name="category",
    ),
    path(
        "category/<slug:category_slug>/<slug:feature_slug>/",
        views.feature_detail,
        name="feature",
    ),
    path(
        "category/<slug:category_slug>/<slug:feature_slug>/process/",
        views.process_feature,
        name="process",
    ),
]
