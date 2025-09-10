

class WeatherStation:
    def __init__(self, name: str):
        self.__name = name
        self.__stations = []
    
    def add_observation(self, observation: str):
        self.__stations.append(observation)
    
    def latest_observation(self):
        if len(self.__stations) == 0:
            return ''
        else:
            return self.__stations[-1]
    
    def number_of_observations(self):
        return len(self.__stations)

    def __str__(self):
        return f'{self.__name}, {len(self.__stations)} observations'

station = WeatherStation("Houston")
station.add_observation("Rain 10mm")
station.add_observation("Sunny")
print(station.latest_observation())

station.add_observation("Thunderstorm")
print(station.latest_observation())

print(station.number_of_observations())
print(station)