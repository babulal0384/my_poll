from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Poll
from .form import CreatePollForm


# 🏠 Home Page - सभी Poll दिखाने के लिए
def home(request):
    polls = Poll.objects.all()
    return render(request, 'Poll/home.html', {'polls': polls})


# ➕ Create Poll Page
def create(request):
    if request.method == 'POST':
        form = CreatePollForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # Save होने के बाद Home पर redirect
    else:
        form = CreatePollForm()

    return render(request, 'Poll/create.html', {'form': form})


# 🗳️ Vote Page
def vote(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)

    if request.method == 'POST':
        selected_option = request.POST.get('poll')

        if selected_option == 'option1':
            poll.option_one_count += 1
        elif selected_option == 'option2':
            poll.option_two_count += 1
        elif selected_option == 'option3':
            poll.option_three_count += 1
        else:
            return HttpResponse("Invalid form option", status=400)

        poll.save()
        return redirect('results', poll.id)

    return render(request, 'Poll/vote.html', {'poll': poll})


# 📊 Results Page
def results(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)
    return render(request, 'Poll/results.html', {'poll': poll})
