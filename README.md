# Сервис управления списками литературы — веб-версия на Django

Учебный проект по дисциплине «Технологии разработки приложений на базе
фреймворков». Развивается поэтапно: консольное приложение на Python (ПР1–ПР3),
веб-интерфейс на Django (ПР5), Django-шаблоны со статикой (ПР6),
Django ORM (ПР9) и формы (ПР11).

## 1. Назначение

Приложение для ведения библиографии и списков чтения: источники (книги,
статьи, ссылки), тематические категории, пользовательские списки литературы
с отметкой статуса чтения. В ПР11 добавлены формы создания, редактирования
и удаления объектов, валидация и загрузка обложек.

## 2. Используемые технологии

- Python 3.10+;
- Django 5.2;
- Django Template Language (DTL);
- Django Forms (`Form`, `ModelForm`);
- HTML5;
- CSS3, Bootstrap 5.3 (CDN);
- Bootstrap Icons (CDN);
- Bootstrap JS bundle (CDN);
- Google Fonts, Inter (CDN);
- собственные CSS, JavaScript, логотип через `{% static %}`;
- Django ORM + SQLite (`db.sqlite3`);
- `MEDIA_ROOT` / `MEDIA_URL` для загрузки обложек;
- Pillow (для `ImageField`);
- pytest, flake8;
- Git.

## 3. Предметная область

Четыре сущности (классы предметной области из ПР3):

- **User** — пользователь-владелец списков: `id`, `full_name`, `email`,
  `login`, `registered_at`;
- **Source** — источник: `id`, `title`, `author`, `year`, `type`
  (книга / статья / ссылка), `cover` (обложка, ImageField, ПР11);
- **Category** — тематическая категория: `id`, `name`, `description`,
  `sources`;
- **ReadingList** — список литературы: `id`, `title`, `owner` (объект `User`),
  `items` (записи с `source`, `category`, `status`), `status`, `created_at`.

Сущности реализованы как Python-классы в пакете `models/` (ПР3). Веб-слой
использует Django-модели из `models.py` приложений (ПР9).

## 4. Структура проекта

framework_based_applications_for_uni/
├── core/ # настройки Django
│ ├── settings.py
│ ├── urls.py
│ ├── asgi.py
│ └── wsgi.py
├── homepage/
│ ├── urls.py # app_name = "homepage"
│ ├── views.py # index, page_not_found
│ ├── templates/homepage/
│ │ └── index.html
│ └── static/homepage/
│ ├── css/style.css
│ ├── js/main.js
│ └── img/logo.svg
├── sources/
│ ├── urls.py # app_name = "sources"
│ ├── views.py # sources_list, source_detail, source_create, source_update, source_delete
│ ├── forms.py # SourceForm, SourceFilterForm (ПР11)
│ ├── models.py # Django-модель Source (ПР9)
│ └── templates/sources/
│ ├── source_list.html
│ ├── source_detail.html
│ ├── source_form.html # ПР11
│ ├── source_confirm_delete.html # ПР11
│ └── includes/source_card.html
├── categories/
│ ├── urls.py # app_name = "categories"
│ ├── views.py # categories_list, category_create, category_update
│ ├── forms.py # CategoryForm (ПР11)
│ ├── models.py # Django-модель Category (ПР9)
│ └── templates/categories/
│ ├── category_list.html
│ └── category_form.html # ПР11
├── reading_lists/
│ ├── urls.py # app_name = "lists"
│ ├── views.py # lists, list_detail, list_create, list_update, item_create
│ ├── forms.py # ReadingListForm, ReadingListItemForm (ПР11)
│ ├── models.py # Django-модели ReadingList, ReadingListItem (ПР9)
│ └── templates/reading_lists/
│ ├── list_list.html
│ ├── list_detail.html
│ ├── list_form.html # ПР11
│ ├── item_form.html # ПР11
│ └── includes/status_badge.html
├── templates/ # шаблоны уровня проекта
│ ├── base.html
│ ├── 404.html
│ └── includes/navigation.html
├── models/ # классы предметной области (ПР3)
│ ├── users.py
│ ├── sources.py
│ ├── categories.py
│ └── lists.py
├── data/ # JSON-хранилище (ПР6) + SQLite (ПР7)
│ ├── users.json
│ ├── sources.json
│ ├── categories.json
│ ├── reading_lists.json
│ └── literature.sqlite
├── media/ # загруженные обложки (ПР11, в .gitignore)
├── sql/ # SQL-скрипты ПР7
│ ├── schema.sql
│ └── queries.sql
├── db/ # модули ПР7
│ ├── database.py
│ └── import_json.py
├── tests/ # pytest
│ ├── test_users.py
│ ├── test_sources.py
│ ├── test_categories.py
│ └── test_lists.py
├── storage.py # JSON → объекты (ПР6)
├── utils.py # безопасный ввод (консоль)
├── main.py # консольная версия (ПР3)
├── manage.py
├── requirements.txt
├── setup.cfg # настройки flake8
├── .gitignore
└── README.md

## 5. Веб-интерфейс

Двухуровневая маршрутизация: корневой `core/urls.py` подключает маршруты
приложений через `include()`, в каждом приложении — свой `urls.py`
с `app_name` и `name=` у маршрутов.

| URL                                   | View-функция                       | Шаблон                               | ПР      |
| ------------------------------------- | ---------------------------------- | ------------------------------------ | ------- |
| `/`                                   | `homepage.views.index`             | `homepage/index.html`                | ПР5–ПР9 |
| `/sources/`                           | `sources.views.sources_list`       | `sources/source_list.html`           | ПР9     |
| `/sources/create/`                    | `sources.views.source_create`      | `sources/source_form.html`           | ПР11    |
| `/sources/<int:source_id>/`           | `sources.views.source_detail`      | `sources/source_detail.html`         | ПР9     |
| `/sources/<int:source_id>/edit/`      | `sources.views.source_update`      | `sources/source_form.html`           | ПР11    |
| `/sources/<int:source_id>/delete/`    | `sources.views.source_delete`      | `sources/source_confirm_delete.html` | ПР11    |
| `/categories/`                        | `categories.views.categories_list` | `categories/category_list.html`      | ПР9     |
| `/categories/create/`                 | `categories.views.category_create` | `categories/category_form.html`      | ПР11    |
| `/categories/<int:category_id>/edit/` | `categories.views.category_update` | `categories/category_form.html`      | ПР11    |
| `/lists/`                             | `reading_lists.views.lists`        | `reading_lists/list_list.html`       | ПР9     |
| `/lists/create/`                      | `reading_lists.views.list_create`  | `reading_lists/list_form.html`       | ПР11    |
| `/lists/<int:list_id>/`               | `reading_lists.views.list_detail`  | `reading_lists/list_detail.html`     | ПР9     |
| `/lists/<int:list_id>/edit/`          | `reading_lists.views.list_update`  | `reading_lists/list_form.html`       | ПР11    |
| `/lists/<int:list_id>/add/`           | `reading_lists.views.item_create`  | `reading_lists/item_form.html`       | ПР11    |

Для динамических адресов используются конвертеры `<int:source_id>`,
`<int:category_id>`, `<int:list_id>`.

Обработка ошибки 404 настроена через
`handler404 = "homepage.views.page_not_found"` в `core/urls.py` и шаблон
`templates/404.html`.

## 6. Django Template Language

HTML вынесен из Python-кода в `.html`-файлы. View-функции готовят контекст
и вызывают `render()`, разметку формирует шаблон.

Используются:

- **`{% extends "base.html" %}`** — наследование общей структуры;
- **`{% block title %}` / `{% block content %}`** — переопределяемые блоки;
- **`{% include %}`** — переиспользуемые фрагменты:
  `includes/navigation.html`, `sources/includes/source_card.html`,
  `reading_lists/includes/status_badge.html`;
- **`{% for %}...{% empty %}`** — циклы с обработкой пустых коллекций;
- **`{% if %}` / `{% elif %}` / `{% else %}`** — условное отображение;
- **`{% url 'namespace:name' %}`** — ссылки через именованные маршруты;
- **`{% csrf_token %}`** — защита POST-форм (ПР11);
- **фильтры `|length`** и **`|default`**.

## 7. Статические файлы

Собственные статические файлы проекта находятся в
`homepage/static/homepage/`:

- `css/style.css` — собственные стили (карточки с hover-эффектом, статусы,
  логотип в навбаре);
- `js/main.js` — вывод текущего года в футер;
- `img/logo.svg` — логотип проекта.

Подключение в `base.html` через `{% load static %}` и
`{% static 'homepage/...' %}`. Bootstrap 5.3 и Bootstrap Icons подключены
через CDN и дополнены собственными стилями.

## 8. Хранение данных (ПР9: Django ORM)

Данные хранятся в реляционной БД SQLite (`db.sqlite3`), доступ — через
Django ORM. Модели описаны в `models.py` приложений `users`, `sources`,
`categories`, `reading_lists`. Миграции — в `*/migrations/`.

### Модели и связи

- `users.User` — `login` (unique), `full_name`, `email`, `registered_at`;
- `sources.Source` — `title`, `author`, `year`, `type` (TextChoices:
  книга/статья/ссылка), `cover` (ImageField, blank=True, null=True, ПР11);
- `categories.Category` — `name`, `description`, `sources = M2M(Source,
related_name="categories")`;
- `reading_lists.ReadingList` — `title`, `owner = FK(User,
on_delete=CASCADE, related_name="reading_lists")`, `status`, `created_at`
  (от абстрактной `TimeStampedModel`);
- `reading_lists.ReadingListItem` — `reading_list = FK(ReadingList,
on_delete=CASCADE, related_name="items")`, `source = FK(Source,
on_delete=CASCADE, related_name="list_items")`, `category =
FK(Category, on_delete=SET_NULL, null=True)`, `status` (TextChoices).

### ORM-запросы

Минимум 15 ORM-выражений реализовано в представлениях:
`all`, `get_object_or_404`, `filter`, `exclude`, `Q`, `order_by`,
`select_related`, `prefetch_related`, `aggregate`, `annotate`, `Count`,
`Paginator`. Подробный чек-лист — в отчёте по ПР9.

## 9. Запуск

### Веб-версия (Django)

Из корня проекта, при активированном виртуальном окружении:

```bash
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
Открыть в браузере: http://127.0.0.1:8000/

Медиафайлы (ПР11)

Обложки сохраняются в media/covers/. Для разработки:

MEDIA_URL = "/media/", MEDIA_ROOT = BASE_DIR / "media" в core/settings.py;
core/urls.py: + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
при DEBUG = True;
media/ в .gitignore (пользовательские файлы не коммитятся).
10. Тесты

bash
python -m pytest -v
Тесты покрывают классы предметной области ПР3: пользователей, источники,
категории, списки литературы. Веб-слой (view-функции, шаблоны, формы)
тестами пока не покрыт.

11. Проверка качества кода

bash
python -m flake8 . --extend-exclude=venv,migrations
Настройки flake8 — в setup.cfg (max-line-length = 99, исключены
venv/, migrations/, автогенерируемые admin.py, apps.py).

Проверка поиска статики:

bash
python manage.py findstatic homepage/css/style.css
python manage.py findstatic homepage/js/main.js
python manage.py findstatic homepage/img/logo.svg
12. Git

Каждый этап фиксируется коммитом с меткой практической работы:

bash
git add .
git commit -m "PR11: формы Source, Category, ReadingList (ModelForm), загрузка обложки"
git log --oneline
13. Текущее состояние и планы

Реализовано (ПР1–ПР9, ПР11)

консольное приложение с объектной моделью (ПР3);
JSON-хранилище с загрузкой в объекты (ПР6);
Django-проект и четыре приложения (ПР5);
двухуровневая маршрутизация с app_name и name;
view-функции с контекстом и render();
кастомная обработка 404 через handler404;
Django Template Language: extends, block, include, for, if,
empty, url, фильтры |length и |default;
базовый шаблон base.html, templates/includes/navigation.html;
собственные статические файлы: CSS, JS, логотип через {% static %};
Django ORM: модели User, Source, Category, ReadingList,
ReadingListItem, связи FK/M2M, миграции, import_from_sqlite (ПР9);
views на ORM (≥15 выражений), пагинация, поиск, фильтр, сортировка (ПР9);
формы ModelForm для Source, Category, ReadingList,
ReadingListItem (ПР11);
создание, редактирование, удаление объектов через формы (ПР11);
валидация: clean_<field>(), clean(), required, min_value (ПР11);
CSRF-защита POST-форм (ПР11);
загрузка обложек (ImageField, MEDIA_ROOT, Pillow) (ПР11);
pytest и flake8;
Git (ветки main, pr11).
Не реализовано (планы)

административная панель (ПР10 — пропущена; можно добавить позже);
аутентификация и авторизация пользователей на сайте;
API (DRF);
тесты веб-слоя и шаблонов;
удаление объектов Category, ReadingList, ReadingListItem через
отдельные view (сейчас удаление есть только у Source).
14. Ограничения этапа

Классы предметной области (models/) не наследуются от Django-моделей:
это два слоя — консольный (ПР3) и веб-слой (ПР9). Django-модели — в
models.py приложений.
Загруженные обложки хранятся в media/ и не коммитятся в Git
(в .gitignore).
DEBUG = True в settings.py — для разработки. Для проверки кастомной
страницы 404 временно выставить DEBUG = False и ALLOWED_HOSTS,
после проверки вернуть обратно.
Удаление Category, ReadingList, ReadingListItem через отдельные
view не реализовано (только Source). При необходимости — добавить
по аналогии с source_delete.
Формы не покрыты автотестами (pytest проверяет только классы ПР3).
15. Формы (ПР11)

Классы форм

sources/forms.py:

SourceForm (ModelForm для Source): поля title, author,
year, type, cover; виджеты Bootstrap (form-control,
form-select); clean_year() — проверка года; clean() — автор
обязателен для книги;
SourceFilterForm (Form для фильтрации): q, type, year_from,
sort.
categories/forms.py:

CategoryForm (ModelForm для Category): поля name, description,
sources; clean_name() — минимум 2 символа, без дублей.
reading_lists/forms.py:

ReadingListForm (ModelForm для ReadingList): title, owner,
status;
ReadingListItemForm (ModelForm для ReadingListItem): source,
category, status; в __init__ исключаются уже добавленные
источники; clean() — защита от дублей.
Views

sources/views.py: source_create, source_update, source_delete
(POST + подтверждение);
categories/views.py: category_create, category_update;
reading_lists/views.py: list_create, list_update, item_create.
Шаблоны

sources/source_form.html — форма создания/редактирования источника
(enctype="multipart/form-data" для обложки);
sources/source_confirm_delete.html — подтверждение удаления (POST);
categories/category_form.html — форма категории;
reading_lists/list_form.html — форма списка;
reading_lists/item_form.html — форма добавления источника в список.
Валидация и защита

CSRF: {% csrf_token %} во всех POST-формах;
is_valid(): серверная проверка перед form.save();
cleaned_data: доступ к проверенным значениям;
clean_<field>(): проверка отдельных полей (год, название
категории);
clean(): проверка взаимосвязанных полей (автор для книги, дубли
источников в списке);
enctype="multipart/form-data": для загрузки обложки;
request.FILES: передаётся во view при создании/редактировании
источника.
Проверенные сценарии

создание источника с обложкой и без;
редактирование источника (замена/удаление обложки);
удаление источника (POST + подтверждение);
создание/редактирование категории (валидация дублей);
создание списка, добавление источника в список (защита от дублей);
некорректные данные: год > 2100 → ошибка; пустой автор для книги →
ошибка; дубль категории → ошибка;
отсутствие {% csrf_token %} → 403.



```
