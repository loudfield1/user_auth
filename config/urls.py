
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from jobs.views import apply_for_job, signup_view
from jobs.views import signup_view, job_list
from django.views.generic import RedirectView
from jobs.views import signup_view, job_list, create_job
from jobs.views import (
    signup_view,
    job_list,
    create_job,
    edit_job,
    delete_job,
    job_applications,
    update_application_status,
)


urlpatterns = [
    path(
        "jobs/<int:job_id>/applications/",
        job_applications,
        name="job_applications",
    ),
    path(
        "applications/<int:application_id>/status/",
        update_application_status,
        name="update_application_status",
    ),

    path(
    "jobs/<int:job_id>/apply/",
    apply_for_job,
    name="apply_for_job",
    ),
    
    path("jobs/create/", create_job, name="create_job"),
    
    path(
        "",
        RedirectView.as_view(pattern_name="job_list"),
        name="home",
    ),

    path("admin/", admin.site.urls),
    path("signup/", signup_view, name="signup"),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login",
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(
            next_page="login"
        ),
        name="logout",
    ),

    path("jobs/", job_list, name="job_list"),
    
    path(
    "jobs/<int:job_id>/edit/",
    edit_job,
    name="edit_job",
    ),
    
    path(
        "jobs/<int:job_id>/delete/",
        delete_job,
        name="delete_job",
    ),
]