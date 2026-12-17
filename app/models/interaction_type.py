import enum

class InteractionType(str, enum.Enum):
        FEED = "FEED"
        PLAY = "PLAY"
        SLEEP = "SLEEP"
        WAKE = "WAKE"