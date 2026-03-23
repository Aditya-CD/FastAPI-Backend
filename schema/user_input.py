from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Annotated, Annotated, Literal
from config.city_tier import tier_1, tier_2

# pydantic model for input data

class UserInput(BaseModel):

    age: Annotated[
        int, Field(..., gt=0, le=120, description="Age of the user", example=30)
    ]
    weight: Annotated[float, Field(..., description="Weight of the user", example=70.0)]
    height: Annotated[float, Field(..., description="Height of the user", example=1.75)]
    income_lpa: Annotated[
        float, Field(..., description="Annual income of the user", example=50)
    ]
    smoker: Annotated[
        bool, Field(..., description="Whether the user smokes", example=0)
    ]
    city: Annotated[str, Field(..., description="City of the user", example="Delhi")]
    occupation: Annotated[
        Literal[
            "retired",
            "freelancer",
            "student",
            "government_job",
            "business_owner",
            "unemployed",
            "private_job",
        ],
        Field(..., description="Occupation of the user"),
    ]

    @field_validator("city")
    @classmethod
    def normalize_city(cls, value: str) -> str:
        return value.strip().title()

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height**2)

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"

    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle-aged"
        else:
            return "senior"

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1:
            return 1
        elif self.city in tier_2:
            return 2
        else:
            return 3
