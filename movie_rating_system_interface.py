from movie_rating_system import *

def movie_rating_menu():
    continue_main_loop = True
    while continue_main_loop:
        print("""
    1. Add a Movie
    2. Rate a Movie
    3. View Average Rating For a Movie
    4. View Average Rating For All Movies
    5. Show all Movies
    6. Exit
    """, end="")
        main_menu_choice = input()
        main_menu_choice = is_valid_input(main_menu_choice)

        if main_menu_choice == None:
            print("Error, Enter a valid number")

        else:
            match main_menu_choice:
                case 1:
                    prompt_user_to_add_movie = True

                    while prompt_user_to_add_movie:
                        movie_name = input("Enter Movie Name: ").strip()

                        if movie_name:
                            movie_added = add_movie(movie_name)
                            print(movie_added)

                            if movie_added != "Movie already exists":
                                prompt_user_to_add_movie = False

                        else:
                            print("Error, Movie name cannot be empty")

                case 2:
                    prompt_user_to_rate_movie = True

                    while prompt_user_to_rate_movie:
                        movie_name = input("Enter Movie Name: ").strip()
                        rating = input("Enter Rating (1-5): ")

                        if is_valid_input(rating) is None:
                            print("Error, Enter a valid number")

                        elif int(rating) < 1 or int(rating) > 5:
                            print("Rating must be between 1 and 5")

                        else:
                            print(rate_movie(movie_name, rating))
                            prompt_user_to_rate_movie = False

                case 3:
                    prompt_user_to_get_average_rating = True
                    while prompt_user_to_get_average_rating:
                        movie_name = input("Enter Movie Name: ")
                        average_movie_rating = average_movie_rating(movie_name)

                        if average_movie_rating is None:
                            print(f"Movie '{movie_name}' not found or has no rating")

                        else:
                            print(f"Average Rating for {movie_name}: {average_movie_rating}")
                            prompt_user_to_get_average_rating = False

                case 4:
                    avgerage_of_all_movies = average_rating_all_movies()

                    if avgerage_of_all_movies is None:
                        print("No movies have been rated yet or no movies exist")

                    else:
                        print(f"Average Rating For All Movies: {avgerage_of_all_movies}")

                case 5:
                    print(get_all_movies())

                case 6:
                    continue_main_loop = False
                    print("Exiting...")
                case _:
                    print("Error, Enter a valid number")

movie_rating_menu()