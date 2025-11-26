import json
import itertools


class Movie:
    def __init__(self, name, year, genre):
        self.name = name
        self.year = year
        self.genre = genre
        self.actors = []
        self.directors = []

    def add_actor(self, actor):
        self.actors.append(actor)

    def add_director(self, director):
        self.directors.append(director)


class Person:
    def __init__(self, name):
        self.name = name
    
    def get_name(self):
        return self.name
    
    def set_name(self, name):
        self.name = name


class Actor(Person):
    pass


class Director(Person):
    pass


def load_movies_from_file(file_path):
    with open(file_path, 'r') as data_file:
        data = json.load(data_file)
    
    movies = []
    actors = {}
    directors = {}
    
    for movie_data in data:
        movie = Movie(movie_data["name"], movie_data["year"], movie_data["genre"])
        movies.append(movie)

        for actor_name in movie_data["actors"]:
            actor_name_lower = actor_name.lower()  # Convert actor name to lowercase
            actor = actors.get(actor_name_lower)
            if actor is None:
                actor = Actor(actor_name_lower)
                actors[actor_name_lower] = actor
            movie.add_actor(actor)

        for director_name in movie_data["directors"]:
            director_name_lower = director_name.lower()  # Convert director name to lowercase
            director = directors.get(director_name_lower)
            if director is None:
                director = Director(director_name_lower)
                directors[director_name_lower] = director
            movie.add_director(director)
    
    return movies, actors, directors


def print_menu():
    print("_______________________________________________________________")
    print("Choose a task by entering the corresponding number:")
    print("1- List all movies of a director")
    print("2- List all movies of an actor")
    print("3- List all directors with whom a given actor has worked")
    print("4- List all actors who have starred in a particular movie")
    print("5- List all different versions of a movie")
    print("6- List all movies made in a given year")
    print("7- List all movies with a specific genre")
    print("8- Exit")


def list_movies_of_director(movies, directors):
    print("Enter the name of the director:")
    director_name = input().strip().lower()  # Convert user input to lowercase
    director = directors.get(director_name)
    if director is None:
        print("No director found with this name!")
        return
    
    count = 0
    for movie in movies:
        if any(d.name.lower() == director_name for d in movie.directors):
            count += 1
            print(f"{count}- {movie.name}")


def list_movies_of_actor(movies, actors):
    print("Enter the name of the actor:")
    actor_name = input().strip().lower()  # Convert user input to lowercase
    actor = actors.get(actor_name)
    if actor is None:
        print("No actor found with this name!")
        return
    
    count = 0
    for movie in movies:
        if any(a.name.lower() == actor_name for a in movie.actors):
            count += 1
            print(f"{count}- {movie.name}")


def list_directors_of_actor(movies, actors):
    print("Enter the name of the actor:")
    actor_name = input().strip().lower()  # Convert user input to lowercase
    actor = actors.get(actor_name)
    if actor is None:
        print("No actor found with this name!")
        return
    
    result = []
    for movie in movies:
        if actor in movie.actors:
            for director in movie.directors:
                if director.name not in result:
                    result.append(director.name)
    
    for i, director_name in enumerate(result, start=1):
        print(f"{i}- {director_name}")


def list_actors_of_movie(movies):
    print("Enter the name of the movie:")
    movie_name = input().strip().lower()  # Convert user input to lowercase
    found = False
    for movie in movies:
        if movie.name.lower() == movie_name:
            found = True
            for i, actor in enumerate(movie.actors, start=1):
                print(f"{i}- {actor.name}")
    
    if not found:
        print("No movie found with this name!")


def list_movie_versions(movies):
    result = []
    for movie1, movie2 in itertools.combinations(movies, 2):
        if movie1.name.lower() == movie2.name.lower():
            result.append(movie1.name)
    
    if len(result) > 0:
        for i, movie_name in enumerate(result, start=1):
            print(f"{i}- {movie_name}")
    else:
        print("No movie found!")


def list_movies_by_year(movies):
    print("Enter the year:")
    year_number = int(input())
    found = False
    result = []
    for movie in movies:
        if movie.year == year_number:
            found = True
            result.append(movie.name)
    
    if found:
        for i, movie_name in enumerate(result, start=1):
            print(f"{i}- {movie_name}")
    else:
        print("No movie found with this year!")


def list_movies_by_genre(movies):
    print("Enter the genre:")
    genre = input().strip().lower()  # Convert user input to lowercase
    found = False
    result = []
    for movie in movies:
        if genre in movie.genre.lower():
            found = True
            result.append(movie.name)
    
    if found:
        for i, movie_name in enumerate(result, start=1):
            print(f"{i}- {movie_name}")
    else:
        print("No movie found with this genre!")


movies, actors, directors = load_movies_from_file('./data.json')

while True:
    print_menu()
    task = int(input().strip())

    if task == 1:
        list_movies_of_director(movies, directors)

    elif task == 2:
        list_movies_of_actor(movies, actors)

    elif task == 3:
        list_directors_of_actor(movies, actors)

    elif task == 4:
        list_actors_of_movie(movies)

    elif task == 5:
        list_movie_versions(movies)

    elif task == 6:
        list_movies_by_year(movies)

    elif task == 7:
        list_movies_by_genre(movies)

    elif task == 8:
        break
