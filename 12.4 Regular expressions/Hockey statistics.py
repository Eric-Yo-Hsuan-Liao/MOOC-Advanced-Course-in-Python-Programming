import json

class HockeyStatisticsApplication:
    def __init__(self, storage_service):
        self.data = storage_service


    def find_player(self):
        name = input("name: ")
        for player in self.data:
            if player['name'] == name:
                total_points = player['assists'] + player['goals']
                print(f"{player['name']:<22} {player['team']:<3} {player['goals']:>2} + {player['assists']:>2} = {total_points:>2}")
    
    def teams(self):
        unique_teams = []
        for player in self.data:
            if player['team'] not in unique_teams:
                unique_teams.append(player['team'])
        unique_teams = sorted(unique_teams)
        for team in unique_teams:
            print(team)
    
    def countries(self):
        unique_countries = []
        for player in self.data:
            if player['nationality'] not in unique_countries:
                unique_countries.append(player['nationality'])
        unique_countries = sorted(unique_countries)
        for nationality in unique_countries:
            print(nationality)

    def players_team(self):
        team = input("team: ")
        players_in_team = []
        for player in self.data:
            if player['team'] == team:
                players_in_team.append(player)
        for player in players_in_team:
            total_points = player['assists'] + player['goals']
        players_in_team = sorted(players_in_team, key = lambda player: player['goals'] + player['assists'], reverse = True)
        for player in players_in_team:
            total_points = player['assists'] + player['goals']
            print(f"{player['name']:<22} {player['team']:<3} {player['goals']:>2} + {player['assists']:>2} = {total_points:>2}")
    
    def players_country(self):
        country = input('country: ')
        players_in_country = []
        for player in self.data:
            if player['nationality'] == country:
                players_in_country.append(player)
        for player in players_in_country:
            total_points = player['assists'] + player['goals']
        players_in_country = sorted(players_in_country, key = lambda player: player['goals'] + player['assists'], reverse = True)
        for player in players_in_country:
            total_points = player['assists'] + player['goals']
            print(f"{player['name']:<22} {player['nationality']:<3} {player['goals']:>2} + {player['assists']:>2} = {total_points:>2}")
    
    def most_points(self):
        how_many = int(input("how many: "))
        for player in self.data:
            total_points = player['assists'] + player['goals']
        players_in_country = sorted(self.data, key = lambda player: (player['goals'] + player['assists'], player['goals']), reverse = True)
        for num in range(how_many):
            player = players_in_country[num]
            total_points = player['assists'] + player['goals']
            print(f"{player['name']:<22} {player['team']:<3} {player['goals']:>2} + {player['assists']:>2} = {total_points:>2}")
    
    def most_goals(self):
        how_many = int(input("how many: "))
        for player in self.data:
            total_points = player['assists'] + player['goals']
        players_in_country = sorted(self.data, key = lambda player: (player['goals'], -player['games']), reverse = True)
        for num in range(how_many):
            player = players_in_country[num]
            total_points = player['assists'] + player['goals']
            print(f"{player['name']:<22} {player['team']:<3} {player['goals']:>2} + {player['assists']:>2} = {total_points:>2}")

    def help(self):
        print("commands:")
        print("0 quit")
        print("1 search for player")
        print("2 teams")
        print("3 countries")
        print("4 players in team")
        print("5 players from country")
        print("6 most points")
        print("7 most goals")

    def execute(self):
        print(f'read the data of {len(data)} players')
        self.help()
        while True:
            user = input("command: ")
            if user == "0":
                break
            elif user == "1":
                self.find_player()
            elif user == "2":
                self.teams()
            elif user == "3":
                self.countries()
            elif user == "4":
                self.players_team()
            elif user == "5":
                self.players_country()
            elif user == "6":
                self.most_points()
            elif user == "7":
                self.most_goals()

file_name = input("file name: ")
with open(file_name) as my_file:
    data = my_file.read()
data = json.loads(data)
app = HockeyStatisticsApplication(data)
app.execute()