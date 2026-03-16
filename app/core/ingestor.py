import polars as pl
from pathlib import Path

class DataIngestor:
    """
    Responsabilidad: Extraer datos y estandarizarlos en un LazyFrame.
    """
    def __init__(self, source_path: str):
        self.source_path = Path(source_path)

    def ingest_csv(self) -> pl.LazyFrame:
        if not self.source_path.exists():
            raise FileNotFoundError(f"Error: No se encontró el archivo en {self.source_path}")
        
        print(f"📥 [Ingestor] Leyendo datos crudos desde: {self.source_path.name}")
        
        # --- NUEVO: DEBUGGER DE COLUMNAS ---
        # Leemos solo 1 fila para no gastar RAM y ver qué nombres de columna hay realmente
        columnas_reales = pl.read_csv(self.source_path, n_rows=1).columns
        print(f"🔍 [Debug Ingestor] Columnas detectadas: {columnas_reales}")
        # -----------------------------------
        
        return pl.scan_csv(self.source_path)