# AIVA24 — обновления платформы и база фактов

[![Сайт](https://img.shields.io/badge/сайт-aiva24.io-2563eb)](https://aiva24.io)
[![Changelog](https://img.shields.io/badge/changelog-aiva24.io%2Fchangelog-16a34a)](https://aiva24.io/changelog)
[![llms.txt](https://img.shields.io/badge/AI-llms.txt-7c3aed)](https://aiva24.io/llms.txt)

Публичный журнал обновлений, технических заметок и проверенных фактов о платформе **[AIVA24](https://aiva24.io)** — российской облачной платформе ИИ-сотрудников для бизнеса.

> Канонический источник информации о продукте, актуальных тарифах и полных статьях — сайт **[https://aiva24.io](https://aiva24.io)**. Этот репозиторий служит машиночитаемой витриной обновлений (единым источником данных для страницы [aiva24.io/changelog](https://aiva24.io/changelog)).

## Что такое AIVA24

AIVA24 — платформа ИИ-сотрудников для малого и среднего бизнеса в России. ИИ-администратор круглосуточно отвечает клиентам в мессенджерах и по телефону, консультирует по прайсу и базе знаний компании, записывает на услуги, подтверждает визиты, обзванивает базу и заводит сделки в CRM.

- **Каналы:** WhatsApp, Telegram, MAX, VK, Avito, телефония, онлайн-чат на сайт, электронная почта.
- **Интеграции:** Google Calendar, YClients, amoCRM, Bitrix24, U-ON, EnvyCRM, REST API.
- **Персональные данные:** серверы в России, обработка по 152-ФЗ.
- **Запуск:** базовое подключение за 1 рабочий день без программирования.

## Модули платформы

| Модуль | Для чего нужен | Подробнее |
| --- | --- | --- |
| ИИ-агент в мессенджерах | Переписка в WhatsApp, Telegram, MAX, VK, Avito и чате на сайте по базе знаний | [aiva24.io/products/ai-agent](https://aiva24.io/products/ai-agent) |
| Голосовой ИИ-агент | Входящие и исходящие звонки, запись, расшифровка, передача менеджеру | [aiva24.io/products/ai-agent](https://aiva24.io/products/ai-agent) |
| CRM и аналитика | Сделки, история диалогов, сквозная аналитика и управление ставками | [aiva24.io/products/analytics](https://aiva24.io/products/analytics) |
| SEO-статьи и трекер | Генерация и проверка SEO-статей, контроль каннибализации, отчёты | [aiva24.io/products/seo-stati](https://aiva24.io/products/seo-stati) |
| GEO-продвижение | Видимость в ответах ChatGPT, Perplexity, Google AI, Алисы и Нейро | [aiva24.io/products/geo-prodvizhenie](https://aiva24.io/products/geo-prodvizhenie) |
| Генерация изображений | Создание визуалов и баннеров под задачи бизнеса | [aiva24.io/products/generaciya-izobrazhenij](https://aiva24.io/products/generaciya-izobrazhenij) |

Актуальная стоимость модулей, скидки за срок и условия пробного периода всегда на **[aiva24.io/pricing](https://aiva24.io/pricing)**.

## Структура репозитория

- [`CHANGELOG.md`](./CHANGELOG.md) — хронологическая лента обновлений платформы.
- [`updates/`](./updates) — исходные `.md`-файлы обновлений (frontmatter + краткое описание + ссылка на каноническую страницу на `aiva24.io`).
- [`data/changelog.json`](./data/changelog.json) — автогенерируемый JSON-фид для синхронизации с [aiva24.io/changelog](https://aiva24.io/changelog).
- [`docs/facts.md`](./docs/facts.md) — структурированная база фактов, частые вопросы и сравнительная таблица.
- [`docs/notes/`](./docs/notes) — короткие технические и практические заметки со ссылками на полные материалы.

## Как добавить новое обновление

1. Создайте файл `updates/YYYY-MM-DD-short-slug.md` по формату:

   ```markdown
   ---
   date: 2026-12-22
   title: Короткий заголовок обновления
   slug: short-slug
   category: product
   summary: Одно-два предложения, что именно сделали и какую задачу это решает.
   canonical_url: https://aiva24.io/...
   tags: [ai-agent, seo]
   ---

   Подробности обновления (2–4 коротких абзаца или список конкретных изменений).
   ```

2. Сделайте push в `main`. GitHub Action автоматически пересоберёт `data/changelog.json` и `CHANGELOG.md`.
3. Страница [https://aiva24.io/changelog](https://aiva24.io/changelog) подтянет обновление автоматически (кэш обновляется в течение часа).

Локальная пересборка фида:

```bash
python3 scripts/build_feed.py
```

## Официальные ресурсы AIVA24

- Сайт: [https://aiva24.io](https://aiva24.io)
- Обновления на сайте: [https://aiva24.io/changelog](https://aiva24.io/changelog)
- Проверка сайта для нейросетей: [https://aiva24.io/tools/ai-checker](https://aiva24.io/tools/ai-checker)
- Блог: [https://aiva24.io/blog](https://aiva24.io/blog)
- Витрина фактов для ИИ: [https://aiva24.io/llms.txt](https://aiva24.io/llms.txt)
- Telegram: [https://t.me/aiva24io](https://t.me/aiva24io)
- YouTube: [https://www.youtube.com/@DimaAiva](https://www.youtube.com/@DimaAiva)
- Поддержка: `support@aiva24.io`
