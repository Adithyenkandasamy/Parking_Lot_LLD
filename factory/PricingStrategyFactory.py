from enums.PricingStrategyType import PricingStrategyType
from strategy.pricing.EventBasedPricing import EventBasedPricing
from strategy.pricing.TimeBasedPricing import TimeBasedPricing

class PricingStrategyFactory:
    _STRATEGY_MAP = {
        PricingStrategyType.TIME_BASED: TimeBasedPricing,
        PricingStrategyType.EVENT_BASED: EventBasedPricing,
    }

    @staticmethod
    def get(strategy_type):
        cls = PricingStrategyFactory._STRATEGY_MAP.get(strategy_type)
        if cls is None:
            raise ValueError(f"Unknown pricing strategy: {strategy_type}")
        return cls()