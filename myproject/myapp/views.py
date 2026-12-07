from django.shortcuts import render 
def home(request):
    return render(request, "apps/home.html") 
def about(request): 
    return render(request, "apps/about.html")
def contact(request):
    context = {
        "email": "support@example.com",
        "phone": "9876543210",
    }
    return render(request, "apps/contact.html", context)