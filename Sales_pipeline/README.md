# Sales Data Pipeline

## Бағдарлама сипаттамасы
Бұл жоба CSV немесе Excel форматындағы сатылым деректерін өңдеуге арналған.

## Құрылым
- **extractors**: Деректерді оқу
- **transformers**: Деректерді тазалау және нормализациялау
- **validators**: Деректерді тексеру
- **matchers**: Дубликаттарды анықтау
- **reports**: Есептер құру
- **orchestrator**: Барлығын басқару

## Орнату
```bash
pip install -r requirements.txt