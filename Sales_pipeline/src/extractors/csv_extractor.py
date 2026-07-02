import pandas as pd
from pathlib import Path
import os


class CSVExtractor:
    """CSV файлынан деректерді оқу"""

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def extract(self) -> pd.DataFrame:
        """CSV файлын оқып, DataFrame қайтару"""
        if not self.file_path.exists():
            raise FileNotFoundError(f"Файл табылмады: {self.file_path}")

        # Файл өлшемін тексеру
        if os.path.getsize(self.file_path) == 0:
            raise ValueError(f"Файл бос: {self.file_path}")

        try:
            df = pd.read_csv(self.file_path, encoding='utf-8')
        except UnicodeDecodeError:
            # Егер utf-8 болмаса, басқа кодировканы қолдану
            df = pd.read_csv(self.file_path, encoding='latin-1')

        if df.empty:
            raise ValueError(f"Файлда деректер жоқ: {self.file_path}")

        print(f"✅ {len(df)} жазба оқылды: {self.file_path.name}")
        print(f"   Бағандар: {list(df.columns)}")
        return df


# Тест
if __name__ == "__main__":
    extractor = CSVExtractor("data/input/sample_sales.csv")
    df = extractor.extract()
    print(df.head())