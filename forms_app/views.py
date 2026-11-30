from django.shortcuts import render
from .forms import FormContatto
from django.http import HttpResponse
def contatti(request):
    form = FormContatto()
    context = {"form": form}
    return render(request, "contatto.html", context)
# Create your views here.

def contatti(request):
    if request.method == "POST":
        form = FormContatto(request.POST)
        if form.is_valid():
            print("Form valido")
            print("Nome:", form.cleaned_data["nome"])
            print("cognome:", form.cleaned_data["cognome"])
            print("email:", form.cleaned_data["email"])
            print("contenuto:", form.cleaned_data["contenuto"])

            print("Salvo il contatto nel database")
            nuovo_contatto = form.save()
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)

            return HttpResponse("<h1>Grazie per averci contattato!</h1>")
    else:
        form = FormContatto()
    content = {"form": form}
    return render(request, "contatto.html", content)

def lista_contatti(request):
    if request.method == "POST":
        form = FormContatto(request.POST)
        if form.is_valid():
            nuovo_contatto = form.save()
            return HttpResponse("<h1>Grazie per averci contattato!</h1>")
    contatti = Contatto.objects.all()
    context = {"contatti": contatti}
    return render(request, "forms_app/lista_contatti.html", context)