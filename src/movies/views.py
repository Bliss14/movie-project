from django.shortcuts import render

# Create your views here.

movies = [
    {
        "id": 1, 
        "title": "Inception",
          "description": "A thief enters dreams to steal secrets.",
          "release_year":"2010",
          "genre":"sci-fi",
    },
    {
        "id": 2,
          "title": "The Matrix", 
          "description": "A hacker discovers reality is a simulation.",
          "release_year":"1999",
          "genre":"action",
     },
    {
        "id": 3,
          "title": "Interstellar", 
          "description": "A team travels through a wormhole to save humanity.",
          "release_year":"2014",
          "genre":"sci-fi",
   }
]
     



def home(request):
    return render(request, 'home.html')

def movie_list(request):
    return render(request, 'movie_list.html',{"movies": movies})

def movie_detail(request, id):
    movie = next((movie for movie in movies if movie["id"] == id), None)
    return render(request, 'movie_detail.html', {"movie": movie})


