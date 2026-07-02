import pandas as pd
from typing import Any, Dict, List, Tuple


class SalesValidator:
    """Сатылым деректерін валидациялау"""

    REQUIRED_COLUMNS = [
        'order_id', 'sale_date', 'client_name',
        'product_name', 'quantity', 'amount'
    ]

    NUMERIC_RULES = {
        'quantity': {'min_exclusive': 0},
        'amount': {'min_inclusive': 0},
        'discount_percent': {'min_inclusive': 0, 'max_inclusive': 100}
    }

    def validate(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Деректерді тексеру
        Қайтарады: (valid_rows, error_rows)
        """
        df = df.copy()
        errors = []

        # 1. Қажетті бағандарды тексеру
        missing_cols = [col for col in self.REQUIRED_COLUMNS if col not in df.columns]
        if missing_cols:
            df['error_reason'] = f"Missing columns: {', '.join(missing_cols)}"
            return df.iloc[0:0], df

        # 2. Әр жолды тексеру
        error_indices = []
        for idx, row in df.iterrows():
            row_errors = self._validate_row(row)
            if row_errors:
                errors.append('; '.join(row_errors))
                error_indices.append(idx)
            else:
                errors.append(None)

        df['error_reason'] = errors

        # Дұрыс және қате жолдарды бөлу
        valid_rows = df[df['error_reason'].isna()].drop(columns=['error_reason']).reset_index(drop=True)
        error_rows = df[df['error_reason'].notna()].reset_index(drop=True)

        print(f"✅ Валидация аяқталды: {len(valid_rows)} дұрыс, {len(error_rows)} қате")
        return valid_rows, error_rows

    def _validate_row(self, row: pd.Series) -> List[str]:
        """Бір жолды тексеру"""
        errors = []

        # Міндетті өрістерді тексеру
        for col in self.REQUIRED_COLUMNS:
            if pd.isna(row.get(col)) or (isinstance(row.get(col), str) and not row.get(col).strip()):
                errors.append(f"{col} толтырылуы міндетті")

        # Сандық мәндерді тексеру
        for col, rules in self.NUMERIC_RULES.items():
            if col not in row.index or pd.isna(row.get(col)):
                continue

            try:
                value = float(row[col])

                if 'min_exclusive' in rules and value <= rules['min_exclusive']:
                    errors.append(f"{col} {rules['min_exclusive']}-ден үлкен болуы керек")
                if 'min_inclusive' in rules and value < rules['min_inclusive']:
                    errors.append(f"{col} {rules['min_inclusive']}-ден кем болмауы керек")
                if 'max_inclusive' in rules and value > rules['max_inclusive']:
                    errors.append(f"{col} {rules['max_inclusive']}-ден артық болмауы керек")
            except:
                errors.append(f"{col} сан болуы керек")

        return errors


# Қолдану мысалы
if __name__ == "__main__":
    df = pd.DataFrame({
        'order_id': [1, 2, 3],
        'sale_date': ['2026-05-25', '2026-05-26', None],
        'client_name': ['Айбек', '', 'Данияр'],
        'product_name': ['Ноутбук', 'Телефон', 'Планшет'],
        'quantity': [1, -1, 2],
        'amount': [500000, 100000, 0]
    })
    validator = SalesValidator()
    valid, errors = validator.validate(df)
    print("Дұрыс жолдар:", len(valid))
    print("Қате жолдар:", len(errors))
    print(errors[['client_name', 'error_reason']] if not errors.empty else "Қате жоқ")