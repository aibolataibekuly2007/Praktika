import pandas as pd
from pathlib import Path
from src.extractors.csv_extractor import CSVExtractor
from src.transformers.column_mapper import ColumnMapper
from src.transformers.normalizer import ClientNormalizer
from src.validators.sales_validator import SalesValidator
from src.matchers.client_matcher import ClientMatcher
from src.reports.report_generator import ReportGenerator


class PipelineOrchestrator:
    """Барлық өңдеу кезеңдерін басқару"""

    def __init__(self, input_file: str):
        self.input_file = input_file
        self.extractor = CSVExtractor(input_file)
        self.mapper = ColumnMapper()
        self.normalizer = ClientNormalizer()
        self.validator = SalesValidator()
        self.matcher = ClientMatcher(threshold=0.7)
        self.reporter = ReportGenerator()

    def run(self):
        """Толық pipeline-ді іске қосу"""
        print("\n" + "=" * 60)
        print("🚀 SALES DATA PIPELINE ІСКЕ ҚОСЫЛДЫ")
        print("=" * 60 + "\n")

        try:
            # 1. Деректерді оқу
            print("📂 1. Деректерді оқу...")
            df = self.extractor.extract()
            print(f"   Оқылған жазбалар: {len(df)}\n")

            # 2. Бағандарды сәйкестендіру
            print("🔄 2. Бағандарды сәйкестендіру...")
            df = self.mapper.transform(df)
            print(f"   Бағандар: {list(df.columns)}\n")

            # 3. Нормализациялау
            print("✨ 3. Деректерді нормализациялау...")
            df = self.normalizer.transform(df)
            print(f"   Үлгі: {df.head(2).to_dict('records')}\n")

            # 4. Валидациялау
            print("✅ 4. Деректерді валидациялау...")
            valid_df, error_df = self.validator.validate(df)
            print(f"   Дұрыс: {len(valid_df)}, Қате: {len(error_df)}\n")

            # 5. Дубликаттарды анықтау
            duplicates = pd.DataFrame()
            if not valid_df.empty:
                print("🔍 5. Дубликаттарды анықтау...")
                duplicates = self.matcher.find_duplicates(valid_df)
                if not duplicates.empty:
                    print(f"   {len(duplicates['group_id'].unique())} дубликат тобы анықталды\n")
                else:
                    print("   Дубликаттар табылмады\n")
            else:
                print("⚠️ 5. Дұрыс деректер жоқ, дубликаттарды тексеру өткізілмейді\n")

            # 6. Есептер құру
            print("📊 6. Есептер құру...")
            self.reporter.generate_clean_report(valid_df)
            self.reporter.generate_errors_report(error_df)
            self.reporter.generate_quality_report(valid_df, error_df)

            print("\n" + "=" * 60)
            print("✅ PIPELINE СӘТТІ АЯҚТАЛДЫ!")
            print("=" * 60)

            # Нәтижені көрсету
            print("\n📋 ҚЫСҚАША НӘТИЖЕ:")
            print(f"   Дұрыс жазбалар: {len(valid_df)}")
            print(f"   Қате жазбалар: {len(error_df)}")
            print(f"   Дубликат топтары: {len(duplicates['group_id'].unique()) if not duplicates.empty else 0}")

            return {
                'valid': valid_df,
                'errors': error_df,
                'duplicates': duplicates
            }

        except Exception as e:
            print(f"\n❌ ҚАТЕЛІК: {e}")
            raise


# Тест
if __name__ == "__main__":
    orchestrator = PipelineOrchestrator("data/input/sample_sales.csv")
    results = orchestrator.run()