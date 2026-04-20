
dict = {}

def add_movie(movie):
    if movie in dict:
        return f"Movie already exists"
    else:
        dict[movie] = []
        return f"Movie '{movie}' added"


def rate_movie(movie, rating):
    rating = int(rating)
    if movie not in dict:
        return f"Movie '{movie}' not found"
    if 1 <= rating <= 5:
        dict[movie].append(rating)
        return f"Rating {rating} added for '{movie}'"
    else:
        return "Rating must be between 1 and 5"

def average_movie_rating(movie):
    if movie not in dict:
        return None #"Movie not found"
    if len(dict[movie]) == 0:
        return None #"Movie has no ratings"
    total_rating = sum(dict[movie])
    return round(total_rating/len(dict[movie]),2)

def average_rating_all_movies():
    if not dict:
        return None
    total = 0
    count = 0
    for movie in dict:
        average = average_movie_rating(movie)
        if average is not None:
            total += average
            count += 1
        if count == 0:
            return None
    return round(total/count,2)

def get_all_movies():
    all_movies = []
    for movies in dict:
        all_movies.append(movies)
    return all_movies

def is_valid_input(user_number):
    if user_number.isdigit():
        return int(user_number)
    else:
        return None