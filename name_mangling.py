class Taxi:
    def __init__(self, driver, location, contact):
        self.driver = driver
        self._location = location
        self.__contact = contact

    def disp(self):
        print(
            "Driver:", self.driver,
            "Location:", self._location,
            "Contact:", self.__contact
        )


taxi = Taxi("TMuneeb", "Abbotsford", "0301-8409986")
taxi.disp()