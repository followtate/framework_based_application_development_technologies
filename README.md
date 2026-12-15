# Сервис управления списками литературы — веб-версия на Django

Учебный проект по дисциплине «Технологии разработки приложений на базе
фреймворков». Развивается поэтапно: консольное приложение на Python (ПР1–ПР3),
веб-интерфейс на Django (ПР5), Django-шаблоны со статикой (ПР6),
Django ORM (ПР9), формы (ПР11), представления на основе классов (ПР13)
и пользовательская подсистема (ПР14).

## 1. Назначение

Приложение для ведения библиографии и списков чтения: источники (книги,
статьи, ссылки), тематические категории, пользовательские списки литературы
с отметкой статуса чтения. В ПР11 добавлены формы создания, редактирования
и удаления объектов, валидация и загрузка обложек. В ПР13 представления
переведены на классы (CBV), добавлена пагинация и примесь `DataMixin`.
В ПР14 реализована пользовательская подсистема: собственная модель `User`
на базе `AbstractUser`, регистрация, вход/выход, смена и восстановление
пароля, профиль, разграничение доступа, группы и разрешения, файловый
почтовый бэкенд.

## 2. Используемые технологии

- Python 3.10+;
- Django 5.2;
- Django Template Language (DTL);
- Django Forms (`Form`, `ModelForm`, `UserCreationForm`);
- Django CBV (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`, `TemplateView`);
- Django Auth (`AbstractUser`, `LoginRequiredMixin`, `PermissionRequiredMixin`, `authenticate`, `login`, `logout`);
- Django Groups & Permissions;
- HTML5;
- CSS3, Bootstrap 5.3 (CDN);
- Bootstrap Icons (CDN);
- Bootstrap JS bundle (CDN);
- Google Fonts, Inter (CDN);
- собственные CSS, JavaScript, логотип через `{% static %}`;
- Django ORM + SQLite (`db.sqlite3`);
- `MEDIA_ROOT` / `MEDIA_URL` для загрузки обложек;
- Pillow (для `ImageField`);
- файловый почтовый бэкенд (`sent_emails/`);
- pytest, flake8;
- Git.

## 3. Предметная область

Четыре сущности (классы предметной области из ПР3):

- **User** — пользователь-владелец списков: `username`, `password`,
  `email`, `full_name`, `is_active`, `is_staff`, `is_superuser`,
  `date_joined` (наследник `AbstractUser`, ПР14);
- **Source** — источник: `id`, `title`, `author`, `year`, `type`
  (книга / статья / ссылка), `cover` (обложка, ImageField, ПР11);
- **Category** — тематическая категория: `id`, `name`, `description`,
  `sources`;
- **ReadingList** — список литературы: `id`, `title`, `owner` (FK на `User`),
  `items` (записи с `source`, `category`, `status`), `status`, `created_at`.

Сущности реализованы как Python-классы в пакете `models/` (ПР3). Веб-слой
использует Django-модели из `models.py` приложений (ПР9, ПР14).

## 4. Структура проекта

framework_based_applications_for_uni/
├── core/ # настройки Django
│ ├── settings.py
│ ├── urls.py
│ ├── asgi.py
│ ├── wsgi.py
│ └── mixins.py # DataMixin, PaginatedListMixin (ПР13)
├── homepage/
│ ├── urls.py # app_name = "homepage"
│ ├── views.py # IndexView (TemplateView), page_not_found
│ ├── templates/homepage/
│ │ └── index.html
│ └── static/homepage/
│ ├── css/style.css
│ ├── js/main.js
│ └── img/logo.svg
├── sources/
│ ├── urls.py # app_name = "sources"
│ ├── views.py # SourceListView, SourceDetailView, SourceCreateView, SourceUpdateView, SourceDeleteView, SourceSearchView, StatsView
│ ├── forms.py # SourceForm, SourceFilterForm (ПР11)
│ ├── models.py # Django-модель Source (ПР9)
│ ├── admin.py
│ └── templates/sources/
│ ├── source_list.html # + блок пагинации (ПР13)
│ ├── source_detail.html
│ ├── source_form.html # ПР11
│ ├── source_confirm_delete.html # ПР11
│ └── includes/source_card.html
├── categories/
│ ├── urls.py # app_name = "categories"
│ ├── views.py # CategoryListView, CategoryCreateView, CategoryUpdateView
│ ├── forms.py # CategoryForm (ПР11)
│ ├── models.py # Django-модель Category (ПР9)
│ ├── admin.py
│ └── templates/categories/
│ ├── category_list.html # + блок пагинации (ПР13)
│ └── category_form.html # ПР11
├── reading_lists/
│ ├── urls.py # app_name = "lists"
│ ├── views.py # ReadingListView, ReadingListDetailView, ReadingListCreateView, ReadingListUpdateView, ReadingListItemCreateView
│ ├── forms.py # ReadingListForm, ReadingListItemForm (ПР11)
│ ├── models.py # Django-модели ReadingList, ReadingListItem (ПР9)
│ ├── admin.py
│ └── templates/reading_lists/
│ ├── list_list.html # + блок пагинации (ПР13)
│ ├── list_detail.html
│ ├── list_form.html # ПР11
│ ├── item_form.html # ПР11
│ └── includes/status_badge.html
├── users/
│ ├── urls.py # register, register_done, profile, profile_edit (ПР14)
│ ├── views.py # RegisterView, RegisterDoneView, ProfileView, ProfileUpdateView (ПР14)
│ ├── forms.py # CustomUserCreationForm (ПР14)
│ ├── models.py # User(AbstractUser) (ПР14)
│ ├── admin.py # UserAdmin(BaseUserAdmin) (ПР14)
│ └── migrations/
├── templates/
│ ├── base.html
│ ├── 404.html
│ ├── includes/navigation.html # + вход/регистрация/профиль/выход (ПР14)
│ ├── registration/ # ПР14
│ │ ├── login.html
│ │ ├── logged_out.html
│ │ ├── password_change_form.html
│ │ ├── password_change_done.html
│ │ ├── password_reset_form.html
│ │ ├── password_reset_done.html
│ │ ├── password_reset_confirm.html
│ │ ├── password_reset_complete.html
│ │ ├── register.html
│ │ └── register_done.html
│ └── users/ # ПР14
│ ├── profile.html
│ └── profile_form.html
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
├── sent_emails/ # файловый почтовый бэкенд (ПР14, в .gitignore)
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
с `app_name` и `name=` у маршрутов. В ПР14 добавлены маршруты
`django.contrib.auth.urls` (`/accounts/`) и `users.urls` (`/users/`).

| URL                                   | View (CBV)                                      | Шаблон                                   | ПР               |
| ------------------------------------- | ----------------------------------------------- | ---------------------------------------- | ---------------- |
| `/`                                   | `homepage.views.IndexView`                      | `homepage/index.html`                    | ПР5–ПР14         |
| `/sources/`                           | `sources.views.SourceListView`                  | `sources/source_list.html`               | ПР9, ПР13        |
| `/sources/search/`                    | `sources.views.SourceSearchView`                | `sources/search.html`                    | ПР9, ПР13        |
| `/sources/stats/`                     | `sources.views.StatsView`                       | `sources/stats.html`                     | ПР9, ПР13        |
| `/sources/create/`                    | `sources.views.SourceCreateView`                | `sources/source_form.html`               | ПР11, ПР13, ПР14 |
| `/sources/<int:source_id>/`           | `sources.views.SourceDetailView`                | `sources/source_detail.html`             | ПР9, ПР13        |
| `/sources/<int:source_id>/edit/`      | `sources.views.SourceUpdateView`                | `sources/source_form.html`               | ПР11, ПР13, ПР14 |
| `/sources/<int:source_id>/delete/`    | `sources.views.SourceDeleteView`                | `sources/source_confirm_delete.html`     | ПР11, ПР13, ПР14 |
| `/categories/`                        | `categories.views.CategoryListView`             | `categories/category_list.html`          | ПР9, ПР13        |
| `/categories/create/`                 | `categories.views.CategoryCreateView`           | `categories/category_form.html`          | ПР11, ПР13, ПР14 |
| `/categories/<int:category_id>/edit/` | `categories.views.CategoryUpdateView`           | `categories/category_form.html`          | ПР11, ПР13, ПР14 |
| `/lists/`                             | `reading_lists.views.ReadingListView`           | `reading_lists/list_list.html`           | ПР9, ПР13, ПР14  |
| `/lists/create/`                      | `reading_lists.views.ReadingListCreateView`     | `reading_lists/list_form.html`           | ПР11, ПР13, ПР14 |
| `/lists/<int:list_id>/`               | `reading_lists.views.ReadingListDetailView`     | `reading_lists/list_detail.html`         | ПР9, ПР13, ПР14  |
| `/lists/<int:list_id>/edit/`          | `reading_lists.views.ReadingListUpdateView`     | `reading_lists/list_form.html`           | ПР11, ПР13, ПР14 |
| `/lists/<int:list_id>/add/`           | `reading_lists.views.ReadingListItemCreateView` | `reading_lists/item_form.html`           | ПР11, ПР13, ПР14 |
| `/accounts/login/`                    | `django.contrib.auth.views.LoginView`           | `registration/login.html`                | ПР14             |
| `/accounts/logout/`                   | `django.contrib.auth.views.LogoutView`          | `registration/logged_out.html`           | ПР14             |
| `/accounts/password_change/`          | `PasswordChangeView`                            | `registration/password_change_form.html` | ПР14             |
| `/accounts/password_reset/`           | `PasswordResetView`                             | `registration/password_reset_form.html`  | ПР14             |
| `/users/register/`                    | `users.views.RegisterView`                      | `registration/register.html`             | ПР14             |
| `/users/register/done/`               | `users.views.RegisterDoneView`                  | `registration/register_done.html`        | ПР14             |
| `/users/profile/`                     | `users.views.ProfileView`                       | `users/profile.html`                     | ПР14             |
| `/users/profile/edit/`                | `users.views.ProfileUpdateView`                 | `users/profile_form.html`                | ПР14             |

Для динамических адресов используются конвертеры `<int:source_id>`,
`<int:category_id>`, `<int:list_id>`.

Обработка ошибки 404 настроена через
`handler404 = "homepage.views.page_not_found"` в `core/urls.py` и шаблон
`templates/404.html`.

## 6. Django Template Language

HTML вынесен из Python-кода в `.html`-файлы. CBV готовят контекст
и вызывают `render()` (через `TemplateResponseMixin`), разметку формирует шаблон.

Используются:

- **`{% extends "base.html" %}`** — наследование общей структуры;
- **`{% block title %}` / `{% block content %}`** — переопределяемые блоки;
- **`{% include %}`** — переиспользуемые фрагменты:
  `includes/navigation.html`, `sources/includes/source_card.html`,
  `reading_lists/includes/status_badge.html`;
- **`{% for %}...{% empty %}`** — циклы с обработкой пустых коллекций;
- **`{% if %}` / `{% elif %}` / `{% else %}`** — условное отображение;
- **`{% if user.is_authenticated %}`** — проверка аутентификации (ПР14);
- **`{% url 'namespace:name' %}`** — ссылки через именованные маршруты;
- **`{% csrf_token %}`** — защита POST-форм (ПР11, ПР14);
- **`{% if is_paginated %}`** — блок пагинации (ПР13);
- **фильтры `|length`**, **`|default`**, **`|date`**.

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

- `users.User` (наследник `AbstractUser`) — `username`, `password`,
  `email`, `full_name`, `is_active`, `is_staff`, `is_superuser`,
  `date_joined` (ПР14);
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

Минимум 15 ORM-выражений реализовано в представлениях (ПР9) и сохранено
при переводе на CBV (ПР13): `all`, `get_object_or_404`, `filter`, `exclude`,
`Q`, `order_by`, `select_related`, `prefetch_related`, `aggregate`,
`annotate`, `Count`, `Paginator`. В ПР14 добавлена фильтрация по владельцу
(`filter(owner=self.request.user)`) и оптимизация запросов
(`select_related`, `prefetch_related`).

## 9. Запуск

### Веб-версия (Django)

Из корня проекта, при активированном виртуальном окружении:

```bash
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
```

````

Открыть в браузере: `http://127.0.0.1:8000/`

### Медиафайлы (ПР11)

Обложки сохраняются в `media/covers/`. Для разработки:

- `MEDIA_URL = "/media/"`, `MEDIA_ROOT = BASE_DIR / "media"` в `core/settings.py`;
- `core/urls.py`: `+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)` при `DEBUG = True`;
- `media/` в `.gitignore` (пользовательские файлы не коммитятся).

### Почта (ПР14)

Файловый бэкенд: письма сохраняются в `sent_emails/`.

```python
EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
EMAIL_FILE_PATH = BASE_DIR / "sent_emails"
DEFAULT_FROM_EMAIL = "noreply@literature.local"
```

`sent_emails/` в `.gitignore`.

## 10. Представления на основе классов (ПР13)

### 10.1. Примеси (`core/mixins.py`)

- **`DataMixin`** — добавляет в контекст `title` и `page_title` (заголовки
  страниц), чтобы не дублировать их в каждом представлении.
- **`PaginatedListMixin(DataMixin)`** — задаёт `paginate_by = 5`,
  добавляет в контекст `query_params` (GET-параметры без `page`) для
  сохранения фильтров при переходе по страницам.

Порядок наследования: примесь указывается **перед** основным классом
(`class SourceListView(PaginatedListMixin, ListView)`), чтобы её методы
и атрибуты имели приоритет в MRO.

### 10.2. Используемые CBV

- `TemplateView` — главная страница (`IndexView`), статистика (`StatsView`);
- `ListView` — списки источников, категорий, списков литературы, поиск;
- `DetailView` — карточка источника, детали списка;
- `CreateView` — создание источника, категории, списка, добавление источника в список;
- `UpdateView` — редактирование источника, категории, списка;
- `DeleteView` — удаление источника.

### 10.3. Пагинация

- `paginate_by = 5` задаётся в `PaginatedListMixin` (или переопределяется в конкретном классе).
- В шаблонах списков (`source_list.html`, `category_list.html`, `list_list.html`)
  добавлен блок `{% if is_paginated %}` с кнопками «Назад/Вперёд» и
  сохранением `query_params`.
- `page_obj` — текущая страница (`Page`), `paginator` — общий пагинатор
  (`Paginator`), `is_paginated` — флаг наличия страниц.

### 10.4. Переопределение методов

- `get_queryset()` — фильтрация, сортировка, `annotate`/`aggregate`.
- `get_context_data()` — добавление заголовков, формы фильтра (`filter_form`),
  связанных объектов (`items`), `query_params`.
- `form_valid()` — сообщения `messages.success()`, назначение владельца
  (`form.instance.owner = self.request.user`).
- `get_form_kwargs()` — передача `reading_list` в `ReadingListItemForm`.
- `dispatch()` — предварительное получение `ReadingList` по `list_id`
  (с проверкой владельца в ПР14).

## 11. Пользовательская подсистема (ПР14)

### 11.1. Модель `User`

`users/models.py`:

```python
class User(AbstractUser):
    full_name = models.CharField(max_length=150, blank=True)
```

- Наследует `AbstractUser`: получает `username`, `password`, `email`,
  `is_active`, `is_staff`, `is_superuser`, `last_login`, `date_joined`.
- `AUTH_USER_MODEL = "users.User"` в `core/settings.py`.
- `users/admin.py` — `UserAdmin(BaseUserAdmin)` с `list_display`
  (`username`, `email`, `full_name`, `is_staff`, `date_joined`).

### 11.2. Аутентификация

- `core/urls.py`: `path("accounts/", include("django.contrib.auth.urls"))`.
- `core/settings.py`: `LOGIN_URL = "login"`,
  `LOGIN_REDIRECT_URL = "homepage:index"`,
  `LOGOUT_REDIRECT_URL = "homepage:index"`.
- Шаблоны `registration/login.html`, `logged_out.html`,
  `password_change_form.html`, `password_change_done.html`,
  `password_reset_form.html`, `password_reset_done.html`,
  `password_reset_confirm.html`, `password_reset_complete.html`.
- `templates/includes/navigation.html`: ссылки «Вход/Регистрация» для
  анонимов, имя пользователя и кнопка «Выйти» (POST с `csrf_token`) для
  авторизованных.

### 11.3. Регистрация

- `users/forms.py`: `CustomUserCreationForm(UserCreationForm)` с полями
  `username`, `email`, `full_name`.
- `users/views.py`: `RegisterView(CreateView)` + `login()` в `form_valid`,
  `RegisterDoneView(TemplateView)`.
- `users/urls.py`: `register`, `register_done`.
- Шаблоны `registration/register.html`, `register_done.html`.

### 11.4. Профиль

- `ProfileView(LoginRequiredMixin, TemplateView)` — просмотр.
- `ProfileUpdateView(LoginRequiredMixin, UpdateView)` — редактирование
  только своего профиля (`get_object` возвращает `self.request.user`).
- Шаблоны `users/profile.html`, `users/profile_form.html`.

### 11.5. Разграничение доступа

- `LoginRequiredMixin` добавлен к `SourceCreateView`, `SourceUpdateView`,
  `SourceDeleteView`, `CategoryCreateView`, `CategoryUpdateView`,
  `ReadingListCreateView`, `ReadingListUpdateView`,
  `ReadingListItemCreateView`.
- Для владельцев (`ReadingList`): `get_queryset()` фильтрует по
  `owner=self.request.user` в `ReadingListView`, `ReadingListDetailView`,
  `ReadingListUpdateView`; в `ReadingListItemCreateView.dispatch()`
  проверяется `owner=request.user`.
- В `ReadingListCreateView.form_valid()` владелец назначается на сервере:
  `form.instance.owner = self.request.user`.
- В `ReadingListForm` поле `owner` убрано (владелец — текущий пользователь).

### 11.6. Группы и разрешения

- Группа `librarian` создаётся через `Group.objects.get_or_create`.
- Разрешения на модели назначаются через `Permission.objects.filter(
content_type=ContentType.objects.get_for_model(...))`.
- В представлениях можно использовать `PermissionRequiredMixin`
  (`permission_required = "sources.add_source"`).

### 11.7. Сброс БД и миграций (при смене модели `User`)

```bash
rm db.sqlite3
rm -rf users/migrations sources/migrations categories/migrations reading_lists/migrations
python manage.py makemigrations users
python manage.py makemigrations sources
python manage.py makemigrations categories
python manage.py makemigrations reading_lists
python manage.py migrate
python manage.py createsuperuser
```

**Почему так:** `reading_lists.ReadingList.owner` ссылается на `users.User`.
При удалении `users/migrations` нужно удалить и миграции остальных приложений,
иначе граф миграций ломается (`NodeNotFoundError`).

## 12. Тесты

```bash
python -m pytest -v
```

Тесты покрывают классы предметной области ПР3: пользователей, источники,
категории, списки литературы. Веб-слой (CBV, шаблоны, формы) тестами
пока не покрыт.

## 13. Проверка качества кода

```bash
python -m flake8 . --extend-exclude=venv,migrations
```

Настройки flake8 — в `setup.cfg` (`max-line-length = 99`, исключены
`venv/`, `migrations/`, автогенерируемые `admin.py`, `apps.py`).

Проверка поиска статики:

```bash
python manage.py findstatic homepage/css/style.css
python manage.py findstatic homepage/js/main.js
python manage.py findstatic homepage/img/logo.svg
```

## 14. Git

Каждый этап фиксируется коммитом с меткой практической работы:

```bash
git add .
git commit -m "PR14: пользовательская подсистема, аутентификация, профиль, разграничение доступа"
git log --oneline
```

`.gitignore` содержит:

```
venv/
__pycache__/
*.pyc
db.sqlite3
media/
sent_emails/
.env
```

## 15. Текущее состояние и планы

### Реализовано (ПР1–ПР9, ПР11, ПР13, ПР14)

- консольное приложение с объектной моделью (ПР3);
- JSON-хранилище с загрузкой в объекты (ПР6);
- Django-проект и четыре приложения (ПР5);
- двухуровневая маршрутизация с `app_name` и `name`;
- кастомная обработка 404 через `handler404`;
- Django Template Language: `extends`, `block`, `include`, `for`, `if`,
  `empty`, `url`, фильтры `|length`, `|default`, `|date`;
- базовый шаблон `base.html`, `templates/includes/navigation.html`;
- собственные статические файлы: CSS, JS, логотип через `{% static %}`;
- Django ORM: модели `User`, `Source`, `Category`, `ReadingList`,
  `ReadingListItem`, связи FK/M2M, миграции (ПР9);
- формы `ModelForm` для `Source`, `Category`, `ReadingList`,
  `ReadingListItem` (ПР11);
- создание, редактирование, удаление объектов через формы (ПР11);
- валидация: `clean_<field>()`, `clean()`, `required`, `min_value` (ПР11);
- CSRF-защита POST-форм (ПР11);
- загрузка обложек (`ImageField`, `MEDIA_ROOT`, Pillow) (ПР11);
- **CBV**: `TemplateView`, `ListView`, `DetailView`, `CreateView`,
  `UpdateView`, `DeleteView` (ПР13);
- **пагинация** (`paginate_by`, `page_obj`, `paginator`, `is_paginated`)
  в списках источников, категорий и списков литературы (ПР13);
- **примеси** `DataMixin` и `PaginatedListMixin` (ПР13);
- **пользовательская модель `User(AbstractUser)`** (ПР14);
- **аутентификация**: вход, выход, смена и восстановление пароля (ПР14);
- **регистрация** (`CustomUserCreationForm`, `RegisterView`,
  `RegisterDoneView`) (ПР14);
- **профиль**: просмотр и редактирование только своего профиля (ПР14);
- **разграничение доступа**: `LoginRequiredMixin`, фильтрация по владельцу,
  назначение владельца на сервере (ПР14);
- **группы и разрешения** (ПР14);
- **файловый почтовый бэкенд** (`sent_emails/`) (ПР14);
- pytest и flake8;
- Git (ветки `main`, `pr11`, `pr13`, `pr14`).

### Не реализовано (планы)

- административная панель (ПР10 — пропущена; можно добавить позже);
- API (DRF);
- тесты веб-слоя (CBV, шаблоны, формы);
- удаление объектов `Category`, `ReadingList`, `ReadingListItem` через
  отдельные CBV (сейчас удаление есть только у `Source`);
- комментарии к объектам (из материалов Яндекс Практикума);
- Django Debug Toolbar (из материалов Яндекс Практикума).

## 16. Ограничения этапа

- Классы предметной области (`models/`) не наследуются от Django-моделей:
  это два слоя — консольный (ПР3) и веб-слой (ПР9). Django-модели — в
  `models.py` приложений.
- Загруженные обложки хранятся в `media/` и не коммитятся в Git
  (в `.gitignore`).
- `sent_emails/` не коммитится в Git (в `.gitignore`).
- `DEBUG = True` в `settings.py` — для разработки. Для проверки кастомной
  страницы 404 временно выставить `DEBUG = False` и `ALLOWED_HOSTS`,
  после проверки вернуть обратно.
- Удаление `Category`, `ReadingList`, `ReadingListItem` через отдельные
  CBV не реализовано (только `Source`).
- Формы не покрыты автотестами (pytest проверяет только классы ПР3).
- В проекте нет аутентификации через сторонние провайдеры (OAuth) —
  только стандартная Django auth.
- Модель `User` использует `username` (а не `login`) и `date_joined`
  (а не `registered_at`) — после ПР14 во всех шаблонах и коде нужно
  использовать новые имена полей.

## 17. Формы (ПР11, ПР14)

### Классы форм

`sources/forms.py`:

- `SourceForm` (`ModelForm` для `Source`): поля `title`, `author`,
  `year`, `type`, `cover`; виджеты Bootstrap; `clean_year()`, `clean()`;
- `SourceFilterForm` (`Form` для фильтрации): `q`, `type`, `year_from`,
  `sort`.

`categories/forms.py`:

- `CategoryForm` (`ModelForm` для `Category`): поля `name`, `description`,
  `sources`; `clean_name()` — минимум 2 символа, без дублей.

`reading_lists/forms.py`:

- `ReadingListForm` (`ModelForm` для `ReadingList`): `title`, `status`
  (поле `owner` убрано в ПР14 — владелец назначается на сервере);
- `ReadingListItemForm` (`ModelForm` для `ReadingListItem`): `source`,
  `category`, `status`; в `__init__` исключаются уже добавленные
  источники; `clean()` — защита от дублей.

`users/forms.py` (ПР14):

- `CustomUserCreationForm(UserCreationForm)` — регистрация с полями
  `username`, `email`, `full_name`.

### Views (CBV)

- `sources/views.py`: `SourceCreateView`, `SourceUpdateView`,
  `SourceDeleteView` (`LoginRequiredMixin`, ПР14);
- `categories/views.py`: `CategoryCreateView`, `CategoryUpdateView`
  (`LoginRequiredMixin`, ПР14);
- `reading_lists/views.py`: `ReadingListCreateView`,
  `ReadingListUpdateView`, `ReadingListItemCreateView`
  (`LoginRequiredMixin`, проверка владельца, ПР14);
- `users/views.py`: `RegisterView`, `RegisterDoneView`, `ProfileView`,
  `ProfileUpdateView` (ПР14).

### Шаблоны

- `sources/source_form.html` — форма создания/редактирования источника
  (`enctype="multipart/form-data"` для обложки);
- `sources/source_confirm_delete.html` — подтверждение удаления (POST);
- `categories/category_form.html` — форма категории;
- `reading_lists/list_form.html` — форма списка;
- `reading_lists/item_form.html` — форма добавления источника в список;
- `registration/login.html`, `logged_out.html`, `password_change_form.html`,
  `password_change_done.html`, `password_reset_form.html`,
  `password_reset_done.html`, `password_reset_confirm.html`,
  `password_reset_complete.html`, `register.html`, `register_done.html` (ПР14);
- `users/profile.html`, `users/profile_form.html` (ПР14).

### Валидация и защита

- CSRF: `{% csrf_token %}` во всех POST-формах;
````
