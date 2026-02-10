from django.shortcuts import render, redirect
from .forms import FeedbackForm

def home(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thankyou')
    else:
        form = FeedbackForm()

    return render(request, 'home.html', {'form': form})


def thankyou(request):
    return render(request, 'thankyou.html')
