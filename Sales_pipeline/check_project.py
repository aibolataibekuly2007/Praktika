import os
from pathlib import Path


def check_project():
    """Жоба құрылымын тексеру"""
    print("=" * 60)
    print("📁 ЖОБА ҚҰРЫЛЫМЫН ТЕКСЕРУ")
    print("=" * 60)

    base_dir = Path.cwd()
    print(f"\nБазалық директория: {base_dir}\n")

    # Қажетті файлдар мен папкалар
    required = [
        "data/input/sample_sales.csv",
        "src/extractors/csv_extractor.py",
        "src/transformers/column_mapper.py",
        "src/transformers/normalizer.py",
        "src/validators/sales_validator.py",
        "src/matchers/client_matcher.py",
        "src/reports/report_generator.py",
        "src/orchestrator/pipeline_orchestrator.py",
        "main.py"
    ]

    for path in required:
        full_path = base_dir / path
        if full_path.exists():
            size = os.path.getsize(full_path) if full_path.is_file() else "DIR"
            print(f"✅ {path} ({size})")
        else:
            print(f"❌ {path} - ТАБЫЛМАДЫ!")

    # CSV файлын тексеру
    csv_path = base_dir / "data/input/sample_sales.csv"
    if csv_path.exists():
        print(f"\n📄 CSV файл өлшемі: {os.path.getsize(csv_path)} байт")
        with open(csv_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            print(f"   Жолдар саны: {len(lines)}")
            print(f"   Алғашқы жол: {lines[0].strip()}")
    else:
        print("\n❌ CSV файл табылмады!")


if __name__ == "__main__":
    check_project()