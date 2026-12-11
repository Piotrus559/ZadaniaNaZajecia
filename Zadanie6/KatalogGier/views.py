import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Gra

def index(request):
    return render(request, 'KatalogGier/index.html')

def API(request):
    Gry = Gra.objects.all()
    Obiekty = ZwrocObiekty(Gry)
    
    return JsonResponse({
        'items': Obiekty
    })

def API_Posortowane_Data(request):
    Gry = Gra.objects.all().order_by("DataWydania")
    Obiekty = ZwrocObiekty(Gry)
    
    return JsonResponse({
        'items': Obiekty
    })

def API_TylkoDostepne(request):
    Gry = Gra.objects.all().filter(Dostepna=True)
    Obiekty = ZwrocObiekty(Gry)
    
    return JsonResponse({
        'items': Obiekty
    })

def API_OstatniRekord(request):
    Gry = Gra.objects.all().order_by('-id')[:1]
    Obiekty = ZwrocObiekty(Gry)
    
    return JsonResponse({
        'items': Obiekty
    })

@require_POST
def API_Dodaj(request):
    try:
        dane = json.loads(request.body)
        Tytul = dane.get("Tytul")
        DataWydania = dane.get("DataWydania")
        Tworcy = dane.get("Tworcy")
        Wydawca = dane.get("Wydawca")
        Dostepna = dane.get("Dostepna")
        Multiplayer = dane.get("Multiplayer")
        Coop = dane.get("Coop")

        if not Dostepna:
            Dostepna = False
        else:
            Dostepna = True
        
        if not Multiplayer:
            Multiplayer = False
        else:
            Multiplayer = True
        
        if not Coop:
            Coop = False
        else:
            Coop = True

        Gra.objects.create(
            Tytul = Tytul,
            DataWydania = DataWydania,
            Tworcy = Tworcy,
            Wydawca = Wydawca,
            Dostepna = Dostepna,
            Multiplayer = Multiplayer,
            Coop = Coop
        )

        return JsonResponse({
            "success": True,
            "message": "Dodano grę",
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            "succes": False,
            "message": "Nieprawidłowe dane JSON"
        }, status=400)



def ZwrocObiekty(gry):
    O = []
    for g in gry:
        O.append({
            "Tytuł": g.Tytul,
            "Data wydania": g.DataWydania,
            "Twórcy": g.Tworcy,
            "Wydawca": g.Wydawca,
            "Dostępna": g.Dostepna,
            "Multiplayer": g.Multiplayer,
            "Coop": g.Coop,
        })
    return O