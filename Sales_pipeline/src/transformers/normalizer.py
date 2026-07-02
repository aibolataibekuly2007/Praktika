import pandas as pd
import re


class ClientNormalizer:
    """Клиент деректерін нормализациялау"""

    @staticmethod
    def normalize_phone(phone: str) -> str:
        """Телефон нөмірін стандартты форматқа келтіру"""
        if pd.isna(phone):
            return None

        # Тек цифрларды ғана аламыз
        digits = re.sub(r'\D', '', str(phone))

        # Қазақстан нөмірлері (8 7XX XXX XX XX)
        if len(digits) == 11 and digits.startswith('8'):
            digits = '7' + digits[1:]
        if len(digits) == 10:
            digits = '7' + digits

        if len(digits) == 11 and digits.startswith('7'):
            return f"+{digits[0]} ({digits[1:4]}) {digits[4:7]}-{digits[7:9]}-{digits[9:11]}"

        return str(phone)

    @staticmethod
    def normalize_name(name: str) -> str:
        """Аты-жөнді бірыңғай форматқа келтіру"""
        if pd.isna(name):
            return None

        # Артық бос орындарды жою
        name = ' '.join(str(name).strip().split())
        # Барлық сөзді бас әріппен жазу
        name = ' '.join(word.capitalize() for word in name.split())
        return name

    @staticmethod
    def normalize_date(date_str: str) -> str:
        """Күнді стандартты форматқа келтіру (YYYY-MM-DD)"""
        if pd.isna(date_str):
            return None

        try:
            date = pd.to_datetime(date_str)
            return date.strftime('%Y-%m-%d')
        except:
            return None

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Барлық клиент деректерін нормализациялау"""
        df = df.copy()

        if 'client_name' in df.columns:
            df['client_name'] = df['client_name'].apply(self.normalize_name)

        if 'phone' in df.columns:
            df['phone'] = df['phone'].apply(self.normalize_phone)

        if 'sale_date' in df.columns:
            df['sale_date'] = df['sale_date'].apply(self.normalize_date)

        print("✅ Деректер нормализацияланды")
        return df


# Қолдану мысалы
if __name__ == "__main__":
    df = pd.DataFrame({
        'client_name': ['  айбЕК  ', 'даНИЯР  ЖҰМАБЕК  '],
        'phone': ['87771234567', '87015553344'],
        'sale_date': ['2026-05-25', '2026/06/01']
    })
    normalizer = ClientNormalizer()
    result = normalizer.transform(df)
    print(result)