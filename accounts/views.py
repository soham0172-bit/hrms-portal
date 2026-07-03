from django.shortcuts import get_object_or_404, render, redirect
from .models import CandidateApplication, User


VACANCIES = [
    {
        "name": "Frontend Developer",
        "detail": "Design team - 4 openings",
        "status": "Active",
        "requirement": "Resume, UI portfolio, React or JavaScript project"
    },
    {
        "name": "Backend Developer",
        "detail": "Engineering team - 5 openings",
        "status": "Active",
        "requirement": "Resume, API project, Python or Django experience"
    },
    {
        "name": "HR Executive",
        "detail": "People team - 3 openings",
        "status": "Reviewing",
        "requirement": "Resume, communication experience, hiring coordination"
    },
    {
        "name": "Data Analyst",
        "detail": "Analytics team - 5 openings",
        "status": "Active",
        "requirement": "Resume, Excel or SQL project, dashboard sample"
    },
]


def register_view(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")

        User.objects.create(
            username=email,
            name=name,
            email=email,
            mobile=mobile,
            password=password
        )

        return redirect("login")

    return render(request, "register.html")


def login_view(request):

    if request.method == "POST":

        return redirect("home")

    return render(request, "login.html")


def home_view(request):

    total_users = User.objects.count()
    total_applications = CandidateApplication.objects.count()

    return render(
        request,
        "home.html",
        {
            "total_users": total_users,
            "total_applications": total_applications
        }
    )


SECTION_DATA = {
    "vacancies": {
        "title": "Open Vacancies",
        "summary": "Active roles currently open for hiring.",
        "items": VACANCIES
    },
    "applications": {
        "title": "Applications",
        "summary": "Candidate applications waiting for screening.",
        "items": [
            {
                "name": "Ananya Rao",
                "detail": "Frontend Developer - resume received",
                "status": "New"
            },
            {
                "name": "Kabir Mehta",
                "detail": "Backend Developer - portfolio attached",
                "status": "Shortlist"
            },
            {
                "name": "Sara Khan",
                "detail": "HR Executive - phone screen pending",
                "status": "Pending"
            },
            {
                "name": "Dev Patel",
                "detail": "Data Analyst - assessment submitted",
                "status": "Review"
            },
        ]
    },
    "interviews": {
        "title": "Interviews",
        "summary": "Upcoming interviews and current interview status.",
        "items": [
            {
                "name": "Ananya Rao",
                "detail": "Technical interview - Monday, 11:00 AM",
                "status": "Scheduled"
            },
            {
                "name": "Kabir Mehta",
                "detail": "Manager round - Tuesday, 2:30 PM",
                "status": "Scheduled"
            },
        ]
    },
    "onboarding": {
        "title": "Onboarding",
        "summary": "New joiners moving through onboarding steps.",
        "items": [
            {
                "name": "Meera Joshi",
                "detail": "Documents verified, laptop allocation pending",
                "status": "In Progress"
            },
            {
                "name": "Arjun Nair",
                "detail": "Offer accepted, joining kit prepared",
                "status": "Ready"
            },
        ]
    },
}


def section_view(request, section):

    data = SECTION_DATA.get(section)

    if not data:
        return redirect("home")

    return render(request, "section.html", data)


def applications_view(request):

    if request.method == "POST":

        CandidateApplication.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            position=request.POST.get("position"),
            resume=request.FILES.get("resume")
        )

        return redirect("applications")

    applications = CandidateApplication.objects.all().order_by("-created_at")

    return render(
        request,
        "applications.html",
        {
            "applications": applications,
            "vacancies": VACANCIES
        }
    )


def application_detail_view(request, id):

    application = get_object_or_404(CandidateApplication, id=id)

    return render(
        request,
        "application_detail.html",
        {"application": application}
    )


def users_view(request):

    users = User.objects.all()

    return render(
        request,
        "users.html",
        {"users": users}
    )
def user_detail_view(request, id):

    employees = {
        1: {
            "name": "Rahul Sharma",
            "role": "Software Engineer",
            "email": "rahul@gmail.com",
            "department": "IT"
        },
        2: {
            "name": "Priya Singh",
            "role": "HR Manager",
            "email": "priya@gmail.com",
            "department": "HR"
        },
        3: {
            "name": "Aman Verma",
            "role": "Data Analyst",
            "email": "aman@gmail.com",
            "department": "Analytics"
        },
        4: {
            "name": "Neha Gupta",
            "role": "Project Manager",
            "email": "neha@gmail.com",
            "department": "Management"
        },
        5: {
            "name": "Rohit Kumar",
            "role": "UI Designer",
            "email": "rohit@gmail.com",
            "department": "Design"
        }
    }

    return render(
        request,
        "user_detail.html",
        employees[id]
    )


def logout_view(request):
    return redirect("login")
