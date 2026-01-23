# Интеллектуальный анализ данных и система сбора данных с Arduino

«Интеллектуальный анализ данных», «Инструментальные средства ИИ» и «Система сбора данных с Arduino»

Python 3, Google-Colab → локальный запуск

## 📂 Структура репозитория

```
├── lab-1-linear-regression/        # МНК и градиентный спуск с нуля
├── lab-2-feature-selection/        # Отбор признаков: CFS, MI, LASSO, …
├── lab-3-naive-bayes/              # Наивный байес (нормальное распределение)
├── lab-4-clustering/               # DBSCAN + t-SNE и внешние метки
├── lab-5-banana-quality/           # Корреляция и энтропия признаков
├── lab-6-spearman/                 # Коэффициент корреляции Спирмена
├── lab-7-optimization/             # Имитация отжига на «подставке для яиц»
└── arduino-data-analyzer/          # Приложение для сбора и анализа данных с Arduino
```

## 🚀 Быстрый старт

### Клонируйте репозиторий

```bash
git clone https://github.com/magistratura-marsu/Intellectual-Data-Analysis.git
cd Intellectual-Data-Analysis
```

### Создайте виртуальное окружение (опционально)

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### Установите зависимости

```bash
pip install -r requirements.txt
```

Запускайте ноутбуки локально или в Google-Colab:
каждая папка содержит .py-файл и дублирующий .ipynb.

## 🧪 Содержание работ

| № | Тема | Коротко о главном |
|---|------|-------------------|
| 1 | Линейная регрессия | МНК (обращение матрицы Гауссом-Жорданом) и градиентный спуск с нуля, R² |
| 2 | Отбор признаков | 6 способов: дисперсия, CFS, взаимная информация, Sequential Selector, exhaustive-wrapper, LASSO/ElasticNet |
| 3 | Классификация | Gaussian Naive Bayes с нуля, accuracy по классам, матрица ошибок |
| 4 | Кластеризация | DBSCAN в исходном и t-SNE-пространстве, Silhouette и ARI |
| 5 | Качество бананов | Корреляционная матрица, энтропия признаков, нормализация |
| 6 | Корреляция Спирмена | 4 способа: scipy, pandas, ручной расчёт, связанные данные |
| 7 | Глобальная оптимизация | Имитация отжига на функции «egg-carton» (-512…512) |
| 8 | Сбор данных с Arduino | Приложение для сбора, сохранения и анализа данных с Arduino |

## 📈 Зависимости

Файл requirements.txt (минимум):

```
numpy
pandas
scipy
scikit-learn
matplotlib
seaborn
openpyxl        # чтение Excel в lab-3
pyserial        # для подключения к Arduino
```

## ⚖️ Лицензия

MIT – делайте с кодом всё, что хотите, но с указанием авторства.

## 🧑‍💻 Автор

GitHub: [github.com/ostrakin](https://github.com/ostrakin)
