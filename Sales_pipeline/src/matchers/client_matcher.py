import pandas as pd
from typing import List, Dict, Tuple


class ClientMatcher:
    """Клиенттерді сәйкестендіру және дубликаттарды анықтау"""

    def __init__(self, threshold: float = 0.8):
        self.threshold = threshold

    def find_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Клиенттер арасындағы дубликаттарды анықтау
        Қайтарады: duplicate_groups DataFrame
        """
        df = df.copy()
        groups = []
        processed = set()

        # Әр клиентті басқаларымен салыстыру
        for i in range(len(df)):
            if i in processed:
                continue

            group = [i]
            for j in range(i + 1, len(df)):
                if j in processed:
                    continue
                if self._is_same_client(df.iloc[i], df.iloc[j]):
                    group.append(j)
                    processed.add(j)

            if len(group) > 1:
                processed.add(i)
                groups.append(group)

        # Нәтижені көрсету
        duplicate_df = pd.DataFrame({
            'group_id': [],
            'client_name': [],
            'phone': [],
            'email': [],
            'row_index': []
        })

        for group_id, group in enumerate(groups):
            for idx in group:
                row = df.iloc[idx]
                duplicate_df = pd.concat([duplicate_df, pd.DataFrame({
                    'group_id': [group_id],
                    'client_name': [row.get('client_name', '')],
                    'phone': [row.get('phone', '')],
                    'email': [row.get('email', '')],
                    'row_index': [idx]
                })])

        duplicate_df = duplicate_df.reset_index(drop=True)
        print(f"✅ {len(groups)} дубликат тобы анықталды")
        return duplicate_df

    def _is_same_client(self, row1: pd.Series, row2: pd.Series) -> bool:
        """Екі клиенттің бір адам екенін тексеру"""
        score = 0
        total = 0

        # Аты-жөн бойынша салыстыру (50% салмақ)
        name1 = str(row1.get('client_name', '')).strip().lower()
        name2 = str(row2.get('client_name', '')).strip().lower()
        if name1 and name2:
            total += 2
            if name1 == name2 or name1 in name2 or name2 in name1:
                score += 2

        # Телефон бойынша салыстыру (30% салмақ)
        phone1 = str(row1.get('phone', '')).replace('+', '').replace(' ', '').replace('-', '')[-10:]
        phone2 = str(row2.get('phone', '')).replace('+', '').replace(' ', '').replace('-', '')[-10:]
        if phone1 and phone2:
            total += 1.2
            if phone1 == phone2:
                score += 1.2

        # Email бойынша салыстыру (20% салмақ)
        email1 = str(row1.get('email', '')).strip().lower()
        email2 = str(row2.get('email', '')).strip().lower()
        if email1 and email2:
            total += 0.8
            if email1 == email2:
                score += 0.8

        if total == 0:
            return False

        return (score / total) >= self.threshold


# Қолдану мысалы
if __name__ == "__main__":
    df = pd.DataFrame({
        'client_name': ['Айбек Қуанышов', 'Айбек Қ.', 'Данияр Ш.', 'Айбек Қуанышов'],
        'phone': ['+7 771 234 5678', '+77012345678', '+77015553344', '+7 771 234 5678'],
        'email': ['aibek@mail.com', 'aibek.q@gmail.com', 'dan@mail.com', 'aibek@mail.com']
    })
    matcher = ClientMatcher(threshold=0.7)
    duplicates = matcher.find_duplicates(df)
    print(duplicates)