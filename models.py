from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Ingredient:
    """Represents one ingredient required for a meal"""
    name: str
    quantity: float
    unit: str


@dataclass(frozen=True)
class Meal:
    """Represents one meal offered by SmartCater"""
    id: str
    name: str
    category: str  # e.g., vegan, quick meals, gluten-free
    ingredients: List[Ingredient]
