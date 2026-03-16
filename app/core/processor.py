import polars as pl
import hashlib
from typing import List
from .schemas import CleanReview

class ReviewProcessor:
    """
    Responsabilidad: Transformar, limpiar y validar datos crudos según las reglas de negocio de NIXAD.
    """
    def __init__(self, raw_data: pl.LazyFrame):
        self.lf = raw_data

    def _generate_id(self, text: str) -> str:
        return hashlib.md5(text.encode('utf-8')).hexdigest()[:10]

    def process_and_clean(self) -> List[CleanReview]:
        print("⚙️ [Procesador] Aplicando reglas de limpieza...")
        
        # Pipeline de limpieza (Ajusta los nombres raw_text/raw_rating según tus columnas reales)
        cleaned_lf = (
            self.lf.rename({
                "body": "raw_text",       
                "rating": "raw_rating",
                "product": "product_name"
            })
            .filter(
                (pl.col("raw_text").is_not_null()) & 
                (pl.col("raw_text").str.len_chars() > 10)
            )
            .with_columns([
                pl.col("raw_text").str.strip_chars().alias("text"),
                pl.col("raw_rating").cast(pl.Int32).alias("rating"),
                pl.col("product_name").fill_null("Unknown Product")
            ])
            .drop_nulls(subset=["text", "rating"])
            .unique(subset=["text"])
        )

        # Ejecutamos las transformaciones
        df = cleaned_lf.collect()

        # Agregamos IDs
        df = df.with_columns(
            pl.col("text").map_elements(self._generate_id, return_dtype=pl.Utf8).alias("review_id")
        )

        # Validación estricta con Pydantic
        validated_reviews = []
        for row in df.iter_rows(named=True):
            try:
                valid_review = CleanReview(**row)
                validated_reviews.append(valid_review)
            except Exception:
                # Silenciamos la fila rota. En el futuro, enviar a un log de errores.
                continue

        print(f"✅ [Procesador] {len(validated_reviews)} reseñas validadas contra el esquema.")
        return validated_reviews