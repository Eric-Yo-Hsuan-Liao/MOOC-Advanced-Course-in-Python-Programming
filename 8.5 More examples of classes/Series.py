

class Series:
    def __init__(self, name: str, seasons: int, genres: list):
        self.title = name
        self.seasons = seasons
        self.genres = genres
        self.genre_string = ", ".join(genres)
        self.total_num_of_ratings = 0
        self.total_rating = 0
    
    def rate(self, rating: int):
        self.total_num_of_ratings += 1
        self.total_rating += rating
        self.avg_rating = round(self.total_rating / self.total_num_of_ratings, 1)
    
    def __str__(self):
        return f'{self.title} ({self.seasons} seasons) \ngenres: {self.genre_string} \n{self.total_num_of_ratings} ratings, average {self.avg_rating} points'


def minimum_grade(rating: float, series_list: list):
    new_list = []
    for series in series_list:
        if series.avg_rating >= rating:
            new_list.append(series)
    return new_list

def includes_genre(genre: str, series_list: list):
    genre_list = []
    for series in series_list:
        if genre in series.genres:
            genre_list.append(series)
    return genre_list

s1 = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
s1.rate(5)

s2 = Series("South Park", 24, ["Animation", "Comedy"])
s2.rate(3)

s3 = Series("Friends", 10, ["Romance", "Comedy"])
s3.rate(2)

series_list = [s1, s2, s3]
print('a minimum grade of 4.5:')
for series in minimum_grade(4.5, series_list):
    print(series.title)

print("genre Comedy:")
for series in includes_genre("Comedy", series_list):
    print(series.title)