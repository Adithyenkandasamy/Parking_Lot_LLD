from enum import Enum, auto

class PricingStrategyType(Enum):
    TIME_BASED = auto()
    EVENT_BASED = auto()