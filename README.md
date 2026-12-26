# Елизавета Чепрасова

**Data Analyst · Business & Operations Analytics**

[Портфолио](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/) · [Резюме](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume/) · [Интерактивные дашборды](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/#dashboards) · [Telegram](https://t.me/ElizavetaCheprasova)

Почти четыре года руководила филиалом оптовой компании в сегменте B2B. Основой моей работы была аналитика продаж, закупок и запасов. По темпу продаж, остаткам и срокам поставки рассчитывала, когда и сколько товара заказать.

## Аналитика в оптовой торговле

С октября 2022 по сентябрь 2026 года руководила командой из 11 человек. Вела закупки у 23 поставщиков и следила за остатками по 5 000 товарных позиций.

- **Отчётность.** Из 40 показателей оставила 10 ключевых. Объединила данные из 1С, CRM и Excel в Power BI. Подготовка и проверка отчёта стали занимать 15 минут вместо 8 часов.
- **Закупки.** За два месяца снизила цены в среднем на 10% относительно первых предложений. По одной позиции цена снизилась с 365 до 210 ₽.
- **Импорт из Китая.** Сравнивала стоимость прямых поставок с учётом логистики и таможенных расходов. Закупочные цены на ключевые позиции снизились в 3–4 раза.
- **Запасы.** Провела ABC/XYZ-анализ, рассчитала страховой запас и точки заказа. Ввела ежемесячный отчёт по неликвидам.
- **Качество данных.** Удаляла дубли в 1С и сверяла остатки с первичными документами. Описала закупку и приёмку в BPMN, сформулировала требования к проверкам и сверяла результаты после обновлений (UAT).
- **Повторные продажи.** Отслеживала интервалы между заказами и готовила персональные предложения клиентам, которые стали покупать реже.

Отдельно занималась аналитикой маркетплейсов. Сверяла отчёты Wildberries и Ozon с 1С и считала маржу с учётом комиссий и логистики.

## Проекты из резюме

В кейсах я разбираю свои рабочие задачи. Данные для расчётов воссоздала, чтобы не раскрывать показатели компании.

| Проект | Что показал анализ |
| --- | --- |
| [A/B-тест скидки](senior-data-analytics/cases/discount/README.md) | При увеличении скидки с 5% до 15% конверсия выросла на 7,65 п. п., а маржинальный доход на участника снизился на 22,48 ₽. Предложила оставить скидку 5%. |
| [Рост выручки](senior-data-analytics/cases/revenue/README.md) | Покупатели стали заказывать чаще. На частоту заказов пришлось 34,28 из 40,77 млн ₽ прироста выручки, или 84%. |
| [Прогноз продаж](senior-data-analytics/cases/forecast/README.md) | На 12 последовательных прогнозах на месяц вперёд ошибка WAPE у Ridge составила 2,44%, у скользящего среднего — 11,77%, у сезонного прогноза — 13,87%. |
| [Оптимизация SQL](senior-data-analytics/cases/sql/README.md) | В тесте на 150 000 строк покрывающий индекс ускорил месячный запрос в SQLite в 20,33 раза. Число заказов, выручка и маржинальный доход совпали. |
| [Подготовка данных](senior-data-analytics/cases/etl/README.md) | Настроила загрузку в Apache Airflow и описала 17 метрик. В отдельном тесте 11 проверок обнаружили все пять типов внесённых ошибок. |

### Клиенты, воронка продаж и доходность запасов

- [Юнит-экономика](senior-data-analytics/sql/02_unit_economics.sql) — средний CAC 2 438,73 ₽. Отношение накопленного маржинального дохода к затратам на привлечение — 18,0. Медианный срок среди окупившихся клиентов — 3 месяца.
- [RFM](senior-data-analytics/python/extend_analytics.py) — разделила 6 500 клиентов на пять сегментов и выделила тех, кто раньше делал крупные заказы, а затем перестал покупать.
- [Когорты](senior-data-analytics/sql/01_retention.sql) — в следующем месяце вернулись 32,34% клиентов с полным периодом наблюдения.
- [Воронка](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/analytical-cases/) — сквозная конверсия снизилась с 34,10% до 29,92%. На 10 000 новых пользователей это 418 завершений урока меньше.
- [Доходность запасов](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/gmroi/) — сравнила два варианта GMROI. На рубль запасов пришлось 2,30 ₽ валовой прибыли вместо 2,00 ₽ (+15%).

[13 прикладных кейсов](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/analytical-cases/) · [English resume](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume-en/)

## Инструменты

SQL (PostgreSQL, SQLite: CTE, оконные функции, индексы) · Python (pandas, NumPy, SciPy, statsmodels) · Power BI (DAX, Power Query) · Excel · 1С · BPMN · Apache Airflow · n8n · Ollama

Для задач бизнес- и системного анализа описываю процессы, требования к данным и критерии приёмки. В [SYNQENTIS BUSINESS](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/synqentis/) можно проследить путь от проверки CSV до сверки отчёта и посмотреть [протокол шести сценариев приёмки](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/assets/models/synqentis/verification.txt).

## Как проверить расчёты

В [архиве для расчётов](senior-data-analytics/case-inputs.zip) шесть таблиц CSV. В них 150 000 заказов, 6 500 клиентов, 5 000 товарных позиций и 240 000 записей об остатках. [Скрипт загрузки](senior-data-analytics/python/build_data.py) проверяет архив и переносит таблицы в SQLite. Источники и формулы собраны в [словаре метрик](senior-data-analytics/governance/metrics_dictionary.csv).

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
