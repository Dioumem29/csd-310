import mysql.connector
from getpass import getpass

# Connect to the movies database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter MySQL password: "),
    database="movies"
)

print("Successfully connected to MySQL!")

# Create a cursor
cursor = db.cursor()


# Function to display film records
def show_films(cursor, title):

    # Retrieve film, genre, and studio information
    cursor.execute("""
        SELECT film_name, film_director,
               genre_name, studio_name
        FROM film
        INNER JOIN genre
            ON film.genre_id = genre.genre_id
        INNER JOIN studio
            ON film.studio_id = studio.studio_id
    """)

    # Retrieve all matching records
    films = cursor.fetchall()

    print("\n-- {} --".format(title))

    # Display each film
    for film in films:
        print("Film Name: {}\nDirector: {}\nGenre Name: {}\nStudio Name: {}\n".format(
            film[0], film[1], film[2], film[3]
        ))
show_films(cursor, "DISPLAYING FILMS")
# Insert a new movie
cursor.execute("""
    INSERT INTO film
    (film_name, film_releaseDate, film_runtime,
     film_director, studio_id, genre_id)
    VALUES (%s, %s, %s, %s, %s, %s)
""", ("Inception", 2010, 148, "Christopher Nolan", 3, 2))

# Save the changes
db.commit()

# Display films after inserting
show_films(cursor, "DISPLAYING FILMS AFTER INSERT")
# Update Alien's genre from SciFi to Horror
cursor.execute("""
    UPDATE film
    SET genre_id = %s
    WHERE film_name = %s
""", (1, "Alien"))

# Save the changes
db.commit()

# Display films after updating
show_films(cursor, "DISPLAYING FILMS AFTER UPDATE - Changed Alien to Horror")

# Delete the movie "Gladiator"
cursor.execute("""
    DELETE FROM film
    WHERE film_name = %s
""", ("Gladiator",))

# Save the changes
db.commit()

# Display films after deleting
show_films(cursor, "DISPLAYING FILMS AFTER DELETE - Removed Gladiator")

# Close the connection
cursor.close()
db.close()