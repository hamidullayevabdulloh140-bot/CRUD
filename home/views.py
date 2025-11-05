from django.shortcuts import render


def post_list_views(request):
    return render(request, 'index.html')


def create_list_views(request):

    return render(request, 'create.html')


def delete_list_views(request, id):

    return render(request, 'delete.html')


def update_list_views(request, id):
    
    return render(request, 'eidt.html')