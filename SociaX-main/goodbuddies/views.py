from django.shortcuts import render


def home_view(request):
    user = request.user
    message ='you need to be logged in to views this page.'


    context = {
        'user': user,
        'message' : message,
        
    }
    return render(request, 'main/home.html', context)
    #return HttpResponse("hellworld")

    