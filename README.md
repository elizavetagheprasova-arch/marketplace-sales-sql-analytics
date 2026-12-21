# Елизавета Чепрасова

**Data Analyst · Business & Operations Analytics**

[Портфолио](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/) · [Резюме](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume/) · [Интерактивные дашборды](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/#dashboards) · [Telegram](https://t.me/ElizavetaCheprasova)

Анализирую продажи, закупки и запасы. Почти четыре года руководила филиалом оптовой компании. Для управленческого отчёта объединила данные из 1С, CRM и Excel в Power BI. Подготовка и проверка отчёта стали занимать 15 минут вместо 8 часов.

## Проекты из резюме

| Проект | Что показал анализ |
| --- | --- |
| [A/B-тест скидки](senior-data-analytics/cases/discount/README.md) | При увеличении скидки с 5% до 15% конверсия выросла на 7,65 п. п., а маржинальный доход на участника снизился на 22,48 ₽. Предложила оставить скидку 5%. |
| [Рост выручки](senior-data-analytics/cases/revenue/README.md) | Покупатели стали заказывать чаще. На частоту заказов пришлось 34,28 из 40,77 млн ₽ прироста выручки, или 84%. |
| [Прогноз продаж](senior-data-analytics/cases/forecast/README.md) | На 12 последовательных прогнозах на месяц вперёд ошибка WAPE у Ridge составила 2,44%, у скользящего среднего — 11,77%, у сезонного прогноза — 13,87%. |
| [Оптимизация SQL](senior-data-analytics/cases/sql/README.md) | В тесте на 150 000 строк покрывающий индекс ускорил месячный запрос в SQLite в 20,33 раза. Число заказов, выручка и маржинальный доход совпали. |
| [Подготовка данных](senior-data-analytics/cases/etl/README.md) | Настроила загрузку в Apache Airflow и описала 17 метрик. В отдельном тесте 11 проверок обнаружили все пять типов внесённых ошибок. |

Расчёты в портфолио выполнены на синтетических данных — код, данные и проверки воспроизводимы в GitHub.

## Инструменты

SQL (PostgreSQL, SQLite: CTE, оконные функции, индексы) · Python (pandas, NumPy, SciPy) · Power BI (DAX, Power Query) · Excel · 1С · BPMN

Для задач бизнес- и системного анализа описываю процессы, требования к данным и критерии приёмки. В [SYNQENTIS BUSINESS](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/synqentis/) можно проследить путь от проверки CSV до сверки отчёта и посмотреть [протокол шести сценариев приёмки](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/assets/models/synqentis/verification.txt).

## Как проверить расчёты

[Генератор данных](senior-data-analytics/python/build_data.py) создаёт 150 000 заказов, 6 500 клиентов, 5 000 товарных позиций и 240 000 записей об остатках. Источники и формулы собраны в [словаре метрик](senior-data-analytics/governance/metrics_dictionary.csv).

Из корня репозитория выполните команды в отдельном окружении Python.

```bash
python -m unittest discover -s tests -p test_operations_cases.py
cd senior-data-analytics
python -m pip install -r requirements.txt
python python/build_data.py
python python/analyze.py
python python/sql_quality_benchmark.py --db data/analytics.sqlite
python python/test_extension.py
python python/ml_forecast.py --self-test --orders data/orders.csv --out bi/ml_forecast
```

Первая команда проверяет [три SQL-запроса](sql/operations_cases.sql) для контроля отрицательных остатков, сверки закупок с оплатами и сравнения плана с фактом. Остальные расчёты сохраняют результаты в каталоге `bi/`. Время выполнения SQL зависит от среды. При повторном запуске стоит сравнить также планы запросов и финансовые итоги.

[Все аналитические задачи](senior-data-analytics/README.md) · [Настройка Airflow](senior-data-analytics/airflow/README.md) · [Сравнение прогнозов](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/ml-forecast/) · [Калькулятор GMROI](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/gmroi/)
