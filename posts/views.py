from django.shortcuts import render


def inicio(request):
    return render(request, "posts/inicio.html")


def lista_posts(request):
    posts = [
        {"id": 1, "titulo": "Primer post", "autor": "Ana"},
        {"id": 2, "titulo": "Segundo post", "autor": "Luis"},
    ]
    return render(request, "posts/lista_posts.html", {"posts": posts})


def acerca_de(request):
    return render(request, "posts/acerca_de.html")
