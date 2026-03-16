from pydantic import BaseModel, Field, field_validator
from typing import Optional

class CleanReview(BaseModel):
    """
    Modelo estricto para las reseñas limpias que consumirá el LLM.
    """
    review_id: str = Field(..., description="ID único o hash de la reseña")
    text: str = Field(..., min_length=10, description="Cuerpo de la reseña, sin ruido")
    rating: int = Field(..., ge=1, le=5, description="Calificación de 1 a 5 estrellas")
    product_name: Optional[str] = Field(default="Unknown Product", description="Nombre del SKU")

    @field_validator('text')
    @classmethod
    def text_must_be_meaningful(cls, v: str) -> str:
        if len(v.strip().split()) < 3:
            raise ValueError('El texto debe tener al menos 3 palabras con sentido')
        return v.strip()