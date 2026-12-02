from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Job, Application
from .forms import SignUpForm, JobForm, ApplicationForm


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignUpForm()

    return render(request, "registration/signup.html", {
        "form": form
    })


def job_list(request):
    jobs = Job.objects.all().order_by("-created_at")

    is_candidate = (
        request.user.is_authenticated
        and request.user.groups.filter(name="Candidate").exists()
    )

    return render(request, "jobs/job_list.html", {
        "jobs": jobs,
        "is_candidate": is_candidate,
    })


@login_required
def create_job(request):
    if not request.user.groups.filter(name="Employer").exists():
        return redirect("job_list")

    if request.method == "POST":
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()

            return redirect("job_list")
    else:
        form = JobForm()

    return render(request, "jobs/create_job.html", {
        "form": form
    })


@login_required
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if job.employer != request.user:
        return redirect("job_list")

    if request.method == "POST":
        form = JobForm(request.POST, instance=job)

        if form.is_valid():
            form.save()
            return redirect("job_list")
    else:
        form = JobForm(instance=job)

    return render(request, "jobs/edit_job.html", {
        "form": form,
        "job": job,
    })


@login_required
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if job.employer != request.user:
        return redirect("job_list")

    if request.method == "POST":
        job.delete()
        return redirect("job_list")

    return render(request, "jobs/delete_job.html", {
        "job": job,
    })


@login_required
def apply_for_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if not request.user.groups.filter(name="Candidate").exists():
        return redirect("job_list")

    already_applied = Application.objects.filter(
        job=job,
        candidate=request.user,
    ).exists()

    if already_applied:
        return redirect("job_list")

    if request.method == "POST":
        form = ApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.candidate = request.user
            application.save()

            return redirect("job_list")
    else:
        form = ApplicationForm()

    return render(request, "jobs/apply_for_job.html", {
        "form": form,
        "job": job,
    })


@login_required
def job_applications(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if job.employer != request.user:
        return HttpResponseForbidden(
            "You cannot view applications for this job."
        )

    applications = job.applications.select_related(
        "candidate"
    ).order_by("-applied_at")

    return render(request, "jobs/job_applications.html", {
        "job": job,
        "applications": applications,
    })

@login_required
def update_application_status(request, application_id):
    if request.method != "POST":
        return redirect("job_list")

    application = get_object_or_404(
        Application,
        id=application_id,
    )

    if application.job.employer != request.user:
        return HttpResponseForbidden(
            "You cannot update this application."
        )

    new_status = request.POST.get("status")

    valid_statuses = [
        choice[0] for choice in Application.STATUS
    ]

    if new_status in valid_statuses:
        application.status = new_status
        application.save(update_fields=["status"])

    return redirect(
        "job_applications",
        job_id=application.job.id,
    )
