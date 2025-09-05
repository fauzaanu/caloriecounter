from pydantic import BaseModel


class MealCalories(BaseModel):
    explanation: str
    estimated_calories: float
