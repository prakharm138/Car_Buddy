from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from orders.models import Order


@login_required
def role_dashboard(request):
    if request.user.role == "mechanic":
        assigned_orders = Order.objects.filter(status__in=["assigned", "pickup", "in_service"]).order_by("-updated_at")[:20]
        return render(request, "users/mechanic_dashboard.html", {"assigned_orders": assigned_orders})
    if request.user.role == "admin":
        all_orders = Order.objects.all().order_by("-created_at")[:30]
        return render(request, "users/admin_dashboard.html", {"all_orders": all_orders})
    my_orders = Order.objects.filter(user=request.user).order_by("-created_at")[:20]
    return render(request, "users/customer_dashboard.html", {"my_orders": my_orders})


@login_required
def ai_assistant(request):
    response = None
    if request.method == "POST":
        symptom = request.POST.get("symptom", "").lower()
        urgency = "Low"
        probable_issue = "General check recommended"
        estimate = "Rs. 800 - Rs. 1,500"
        if any(k in symptom for k in ["brake", "stopping", "squeak"]):
            urgency = "High"
            probable_issue = "Brake pad or brake fluid issue"
            estimate = "Rs. 2,000 - Rs. 6,000"
        elif any(k in symptom for k in ["engine", "overheat", "smoke"]):
            urgency = "High"
            probable_issue = "Engine cooling/combustion issue"
            estimate = "Rs. 3,500 - Rs. 15,000"
        elif any(k in symptom for k in ["battery", "start", "ignition"]):
            urgency = "Medium"
            probable_issue = "Battery or starter motor issue"
            estimate = "Rs. 1,500 - Rs. 7,000"
        elif any(k in symptom for k in ["ac", "cooling"]):
            urgency = "Medium"
            probable_issue = "AC compressor/gas line issue"
            estimate = "Rs. 1,200 - Rs. 8,000"
        response = {
            "urgency": urgency,
            "probable_issue": probable_issue,
            "estimate": estimate,
        }
    return render(request, "users/ai_assistant.html", {"response": response})
