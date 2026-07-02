import pandas as pd
from pathlib import Path


class ReportGenerator:
    """Есептік файлдарды қалыптастыру"""

    def __init__(self, output_dir: str = "data/output/"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_clean_report(self, df: pd.DataFrame, filename: str = "clean_sales.xlsx"):
        """Тазартылған деректер есебі"""
        path = self.output_dir / filename
        df.to_excel(path, index=False)
        print(f"✅ Таза деректер сақталды: {path}")
        return path

    def generate_errors_report(self, df: pd.DataFrame, filename: str = "errors.xlsx"):
        """Қате жазбалар есебі"""
        if df.empty:
            print("⚠️ Қате жазбалар жоқ")
            return None

        path = self.output_dir / filename
        df.to_excel(path, index=False)
        print(f"✅ Қате жазбалар сақталды: {path}")
        return path

    def generate_quality_report(self, valid_df: pd.DataFrame, error_df: pd.DataFrame,
                                filename: str = "quality_report.xlsx"):
        """Сапа туралы жиынтық есеп"""
        total = len(valid_df) + len(error_df)
        quality_percent = (len(valid_df) / total * 100) if total > 0 else 0

        summary = {
            'Көрсеткіш': ['Жалпы жазбалар', 'Дұрыс жазбалар', 'Қате жазбалар',
                          'Сапа деңгейі (%)', 'Сапа бағасы'],
            'Мәні': [total, len(valid_df), len(error_df),
                     round(quality_percent, 2),
                     'Жақсы' if quality_percent >= 90 else 'Орташа' if quality_percent >= 70 else 'Төмен']
        }

        summary_df = pd.DataFrame(summary)

        path = self.output_dir / filename
        with pd.ExcelWriter(path) as writer:
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
            if not valid_df.empty:
                valid_df.head(100).to_excel(writer, sheet_name='Sample_Valid', index=False)
            if not error_df.empty:
                error_df.head(100).to_excel(writer, sheet_name='Sample_Errors', index=False)

        print(f"✅ Сапа есебі сақталды: {path}")
        print(f"📊 Сапа деңгейі: {round(quality_percent, 2)}%")
        return path


# Қолдану мысалы
if __name__ == "__main__":
    valid_df = pd.DataFrame({'order_id': [1, 2, 3], 'amount': [1000, 2000, 3000]})
    error_df = pd.DataFrame({'order_id': [4], 'amount': [None], 'error_reason': ['amount толтырылуы міндетті']})

    reporter = ReportGenerator()
    reporter.generate_clean_report(valid_df)
    reporter.generate_errors_report(error_df)
    reporter.generate_quality_report(valid_df, error_df)