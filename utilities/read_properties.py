import configparser

config = configparser.RawConfigParser()
config.read(".\\configurations\\config.ini")

class Read_config:
    @staticmethod
    def discover_home_page():
        page = config.get('Discover login info','discover_home_page')
        return page



