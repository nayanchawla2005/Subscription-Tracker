from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from .models import Subscription
from .forms import SubscriptionForm
from datetime import date

@login_required
def home(request):
    subscriptions = Subscription.objects.filter(user=request.user)

    total_monthly = 0
    alerts = []

    for sub in subscriptions:
        # 💰 Cost Calculation
        if sub.billing_cycle == 'Monthly':
            total_monthly += sub.cost
        else:
            total_monthly += sub.cost / 12

        # 🔔 Reminder Logic
        today = date.today()
        days_left = (sub.next_billing_date - today).days

        if days_left < 0:
            sub.status = "Expired"
            alerts.append(f"{sub.name} has expired!")

        elif days_left <= 3:
            sub.status = f"⚠️ Due in {days_left} days"
            alerts.append(f"{sub.name} is due in {days_left} days!")

        else:
            sub.status = f"✅ {days_left} days left"

        # 📧 EMAIL REMINDER (only 1 day before)
        if days_left == 1 and request.user.email:
            send_mail(
                subject='Subscription Reminder',
                message=f'{sub.name} renews tomorrow!',
                from_email='noreply@example.com',
                recipient_list=[request.user.email],
                fail_silently=True,
            )

    total_yearly = total_monthly * 12

    return render(request, 'home.html', {
        'subscriptions': subscriptions,
        'total_monthly': total_monthly,
        'total_yearly': total_yearly,
        'alerts': alerts
    })


# 🔒 ADD SUBSCRIPTION
@login_required
def add_subscription(request):
    if request.method == 'POST':
        form = SubscriptionForm(request.POST)
        if form.is_valid():
            sub = form.save(commit=False)
            sub.user = request.user   # 👈 link to logged-in user
            sub.save()
            return redirect('home')
    else:
        form = SubscriptionForm()

    return render(request, 'add_subscription.html', {'form': form})


# 🔒 EDIT SUBSCRIPTION
@login_required
def edit_subscription(request, id):
    sub = get_object_or_404(Subscription, id=id, user=request.user)

    if request.method == 'POST':
        form = SubscriptionForm(request.POST, instance=sub)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = SubscriptionForm(instance=sub)

    return render(request, 'edit_subscription.html', {'form': form})


# 🔒 DELETE SUBSCRIPTION
@login_required
def delete_subscription(request, id):
    sub = get_object_or_404(Subscription, id=id, user=request.user)
    sub.delete()
    return redirect('home')

