import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from app.core.ingestor import DataIngestor
from app.core.processor import ReviewProcessor

def main():
    # 1. Configuración
    input_csv_path = "data/raw/test.csv"
    
    print("🚀 Iniciando NIXAD Pipeline V1.0...\n")
    
    try:
        # 2. Ingesta (El Ingestor solo lee)
        ingestor = DataIngestor(source_path=input_csv_path)
        raw_lazy_frame = ingestor.ingest_csv()
        
        # 3. Procesamiento (El Procesador solo limpia)
        processor = ReviewProcessor(raw_data=raw_lazy_frame)
        clean_data = processor.process_and_clean()

        # 4. Salida
        if clean_data:
            print("\n🔥 Pipeline completado. Primer registro:")
            print(clean_data[0].model_dump_json(indent=2))
        else:
            print("\n⚠️ El archivo se procesó, pero no sobrevivió ninguna reseña.")
            
    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(f"❌ Error crítico en el pipeline: {e}")

if __name__ == "__main__":
    main()