import pandas as pd


class ColumnMapper:
    """Баған атауларын бірыңғай форматқа келтіру"""

    COLUMN_MAP = {
        'order_id': 'order_id',
        'order_number': 'order_id',
        'sale_date': 'sale_date',
        'date': 'sale_date',
        'client_name': 'client_name',
        'customer_name': 'client_name',
        'client': 'client_name',
        'product_name': 'product_name',
        'product': 'product_name',
        'quantity': 'quantity',
        'qty': 'quantity',
        'amount': 'amount',
        'total': 'amount',
        'discount_percent': 'discount_percent',
        'discount': 'discount_percent',
        'source': 'source',
        'phone': 'phone',
        'email': 'email'
    }

    REQUIRED_COLUMNS = ['order_id', 'sale_date', 'client_name',
                        'product_name', 'quantity', 'amount',
                        'discount_percent', 'source', 'phone', 'email']

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Баған атауларын стандартты форматқа келтіру"""
        df = df.copy()

        # Бар бағандарды сәйкестендіру
        renamed_cols = {}
        for col in df.columns:
            col_lower = col.lower().strip()
            if col_lower in self.COLUMN_MAP:
                renamed_cols[col] = self.COLUMN_MAP[col_lower]

        df_renamed = df.rename(columns=renamed_cols)

        # Жоқ бағандарды қосу
        for col in self.REQUIRED_COLUMNS:
            if col not in df_renamed.columns:
                df_renamed[col] = None

        result = df_renamed[self.REQUIRED_COLUMNS]
        print(f"✅ Бағандар сәйкестендірілді: {list(result.columns)}")
        return result


# Тест
if __name__ == "__main__":
    df = pd.DataFrame({
        'customer_name': ['Айбек', 'Данияр'],
        'order_number': [1, 2],
        'total': [10000, 20000]
    })
    mapper = ColumnMapper()
    result = mapper.transform(df)
    print(result)