from django.shortcuts import render

def aboutus(request):
    return render(request, 'aboutus.html')

def contactus(request):
    return render(request, 'contactus.html')

def recap(request):
    return render(request, 'recap.html')


def teams(request):

    team_list = ["RCB", "CSK", "Mumbai"]

    return render(request, 'teams.html', {
        'teams': team_list
    })
