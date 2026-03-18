# Movie Store

movies = []


def findMovie(name):
    for movie in movies:
        if(movie['movie_name'].lower() == name.lower()):
            return movie
    return -1


def insertMovie():
    movie_name = input("Enter movie name")
    movie_type = input("Enter movie type")
    movies.append({
        "movie_name": movie_name,
        "movie_type": movie_type
    })
    print("Inserted Successfully")


def show_movies():
    print("Here are all the movie")
    for movie in movies:
        print(movie)

def find_movie():
    movie_name = input("Enter the movie name")
    result = findMovie(name=movie_name)
    if(result == -1):
        print("No movie present there")
    else:
        print(result)

def movieStore():
    print("Welcome to Movie Store")
    print("Press I to insert movie, S to show all movie, F to find a movie, Q to quit the program")

    while(True):
        user_option = input("Select any option").lower()
        if(user_option not in ["i","s","f","q"]):
            print("---------------------------------Wrong Input, try again-------------------------")
        else:
            if(user_option == "q"):
                print("Quitting the program")
                break
            
            if(user_option == "s"):
                show_movies()

            if(user_option == "i"):
                insertMovie()

            if(user_option == "f"):
                find_movie()
    
movieStore()