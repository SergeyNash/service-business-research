# Каталог 17 навыков

Выберите навык по задаче. В последнем столбце открывается исходная инструкция из ChatGPT. В папке каждого навыка также лежат настройки отображения и ресурсы, если они используются.

## Исследования и возможности

| Навык | Для чего | ChatGPT |
|---|---|---|
| [service-it-digest](service-it-digest/SKILL.md) | Мониторинг ИТ-событий и недельный обзор | [Оригинал](service-it-digest/SKILL.chatgpt.md) |
| [research-opportunities](research-opportunities/SKILL.md) | Отбор до трёх бизнес-возможностей и история проверок | [Оригинал](research-opportunities/SKILL.chatgpt.md) |
| [research-discovery](research-discovery/SKILL.md) | Выбор темы и постановка вопроса | [Оригинал](research-discovery/SKILL.chatgpt.md) |
| [research-prior-art](research-prior-art/SKILL.md) | Поиск аналогов, практик и доказательств | [Оригинал](research-prior-art/SKILL.chatgpt.md) |
| [study-paper](study-paper/SKILL.md) | Критический разбор научной статьи | [Оригинал](study-paper/SKILL.chatgpt.md) |
| [research-synthesis](research-synthesis/SKILL.md) | Выводы по исследованию и границы применимости | [Оригинал](research-synthesis/SKILL.chatgpt.md) |

## Бизнес, продукт и процессы

| Навык | Для чего | ChatGPT |
|---|---|---|
| [service-value-stream](service-value-stream/SKILL.md) | Восстановление процесса по материалам, поиск потерь и план изменений | [Оригинал](service-value-stream/SKILL.md) |
| [productologist](productologist/SKILL.md) | Продуктовые подходы, потребности клиентов, гипотезы и эксперименты | [Оригинал](productologist/SKILL.md) |
| [analyze-financial-portfolio](analyze-financial-portfolio/SKILL.md) | Анализ выручки, маржи, динамики и концентрации портфеля | [Оригинал](analyze-financial-portfolio/SKILL.md) |
| [b2b-infrastructure-osint](b2b-infrastructure-osint/SKILL.md) | Исследование компаний и признаков потребности в ИТ-услугах | [Оригинал](b2b-infrastructure-osint/SKILL.md) |
| [mna-infrastructure-market](mna-infrastructure-market/SKILL.md) | Оценка рынка инфраструктурных услуг при слияниях и поглощениях | [Оригинал](mna-infrastructure-market/SKILL.md) |

## Коммуникации и оформление

| Навык | Для чего | ChatGPT |
|---|---|---|
| [humanize-ru](humanize-ru/SKILL.md) | Редактура русского текста с сохранением авторского стиля | [Оригинал](humanize-ru/SKILL.md) |
| [business-correspondence](business-correspondence/SKILL.md) | Письма, сообщения и документы для принятия решений | [Оригинал](business-correspondence/SKILL.md) |
| [handle-irrational-people](handle-irrational-people/SKILL.md) | Подготовка к сложным разговорам и разбор поведения | [Оригинал](handle-irrational-people/SKILL.md) |
| [publish-structured-result](publish-structured-result/SKILL.md) | Выбор формата и оформление результата | [Оригинал](publish-structured-result/SKILL.md) |

## Личные задачи и собеседования

| Навык | Для чего | ChatGPT |
|---|---|---|
| [personal-assistant](personal-assistant/SKILL.md) | Разбор решений, рабочих и личных ситуаций | [Оригинал](personal-assistant/SKILL.md) |
| [man-osint](man-osint/SKILL.md) | Публичный профессиональный опыт кандидата и вопросы к интервью | [Оригинал](man-osint/SKILL.md) |

## Как получить исходную копию

У шести исследовательских навыков `SKILL.md` адаптирован для работы в этом проекте, а `SKILL.chatgpt.md` сохраняет исходные инструкции. У остальных один общий `SKILL.md`. Общие файлы хранятся в одном экземпляре.

Из корня репозитория выполните `python scripts/export_skills.py`. В новой локальной папке `.research/export/` появятся 17 комплектов с исходными именами файлов. Скрипт не устанавливает навыки, не обращается к сети и не перезаписывает существующий каталог. Для другой папки укажите путь первым аргументом.
