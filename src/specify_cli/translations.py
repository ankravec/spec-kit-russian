"""
Переводы для Specify CLI
"""

# Словарь переводов
TRANSLATIONS = {
    # Основные сообщения
    "Initializing git repository...": "Инициализация git репозитория...",
    "Git repository initialized": "Git репозиторий инициализирован",
    "Error initializing git repository:": "Ошибка инициализации git репозитория:",
    "Fetching latest release information...": "Получение информации о последнем релизе...",
    "Error fetching release information": "Ошибка получения информации о релизе",
    "Fetch Error": "Ошибка получения",
    "No matching release asset found": "Не найден подходящий ресурс релиза",
    "Available Assets": "Доступные ресурсы",
    "Found template:": "Найден шаблон:",
    "Size:": "Размер:",
    "Release:": "Релиз:",
    "Downloading template...": "Загрузка шаблона...",
    "Error downloading template": "Ошибка загрузки шаблона",
    "Download Error": "Ошибка загрузки",
    "Downloaded:": "Загружено:",
    "Downloading...": "Загрузка...",
    "Extracting template...": "Извлечение шаблона...",
    "ZIP contains": "ZIP содержит",
    "items": "элементов",
    "Extracted": "Извлечено",
    "items to temp location": "элементов во временное расположение",
    "Found nested directory structure": "Найдена вложенная структура директорий",
    "Merging directory:": "Слияние директории:",
    "Overwriting file:": "Перезапись файла:",
    "Template files merged into current directory": "Файлы шаблона объединены в текущую директорию",
    "items to": "элементов в",
    "Flattened nested directory structure": "Выровнена вложенная структура директорий",
    "Error extracting template:": "Ошибка извлечения шаблона:",
    "Extraction Error": "Ошибка извлечения",
    "Cleaned up:": "Очищено:",
    "Updated execute permissions on": "Обновлены права выполнения для",
    "script(s) recursively": "скрипт(ов) рекурсивно",
    "Some scripts could not be updated:": "Некоторые скрипты не удалось обновить:",
    
    # Сообщения проверки инструментов
    "available": "доступен",
    "not found": "не найден",
    "Checking system requirements...": "Проверка системных требований...",
    "System Requirements Check": "Проверка системных требований",
    "All required tools are available": "Все необходимые инструменты доступны",
    "Some tools are missing": "Некоторые инструменты отсутствуют",
    "Install the missing tools and try again": "Установите недостающие инструменты и попробуйте снова",
    "Specify CLI is ready to use!": "Specify CLI готов к использованию!",
    
    # Сообщения инициализации
    "Project Setup": "Настройка проекта",
    "contacting GitHub API": "обращение к GitHub API",
    "Download template": "Загрузка шаблона",
    "Extract template": "Извлечение шаблона",
    "Remove temporary archive": "Удаление временного архива",
    "Initialize git repository": "Инициализация git репозитория",
    "Set script permissions recursively": "Установка прав скриптов рекурсивно",
    "Flatten nested directory": "Выравнивание вложенной директории",
    "updated": "обновлено",
    "failed": "не удалось",
    "entries": "записей",
    "temp": "временно",
    
    # Сообщения выбора
    "Select an option": "Выберите опцию",
    "Use ↑/↓ to navigate, Enter to select, Esc to cancel": "Используйте ↑/↓ для навигации, Enter для выбора, Esc для отмены",
    "Selection cancelled": "Выбор отменен",
    "Selection failed.": "Выбор не удался.",
    
    # Сообщения об ошибках
    "Error running command:": "Ошибка выполнения команды:",
    "Exit code:": "Код выхода:",
    "Error output:": "Вывод ошибки:",
    "Project name cannot be empty when not using --here": "Имя проекта не может быть пустым при неиспользовании --here",
    "Current directory is not empty": "Текущая директория не пуста",
    "Use --force to merge into non-empty directory": "Используйте --force для слияния в непустую директорию",
    "Project directory already exists": "Директория проекта уже существует",
    "Use a different name or remove the existing directory": "Используйте другое имя или удалите существующую директорию",
    "Error:": "Ошибка:",
    "is required for": "требуется для",
    "projects": "проектов",
    
    # Предупреждения безопасности
    "Security Notice": "Уведомление о безопасности",
    "This will create AI agent files in": "Это создаст файлы ИИ-агента в",
    "These files may execute commands on your system": "Эти файлы могут выполнять команды в вашей системе",
    "Only proceed if you trust the source": "Продолжайте только если доверяете источнику",
    "Do you want to continue?": "Хотите продолжить?",
    "Operation cancelled": "Операция отменена",
    
    # Сообщения успеха
    "Project created successfully!": "Проект успешно создан!",
    "Project initialized successfully!": "Проект успешно инициализирован!",
    "Next steps:": "Следующие шаги:",
    "Navigate to your project:": "Перейдите в ваш проект:",
    "Start your AI coding agent": "Запустите ваш ИИ-агент кодирования",
    "Begin with the /constitution command": "Начните с команды /constitution",
    "Run 'specify --help' for usage information": "Выполните 'specify --help' для информации об использовании",
    
    # Баннер и заголовки
    "GitHub Spec Kit - Spec-Driven Development Toolkit": "GitHub Spec Kit - Набор инструментов спецификационно-ориентированной разработки",
    "Setup tool for Specify spec-driven development projects": "Инструмент настройки для проектов спецификационно-ориентированной разработки Specify",
    
    # Справка по командам
    "Name for your new project directory": "Имя для новой директории проекта",
    "optional if using --here, or use '.' for current directory": "необязательно при использовании --here, или используйте '.' для текущей директории",
    "AI assistant to use": "ИИ-ассистент для использования",
    "Script type to use": "Тип скрипта для использования",
    "Skip checks for AI agent tools": "Пропустить проверки инструментов ИИ-агентов",
    "Skip git repository initialization": "Пропустить инициализацию git репозитория",
    "Initialize project in the current directory": "Инициализировать проект в текущей директории",
    "Force merge/overwrite when using --here": "Принудительное слияние/перезапись при использовании --here",
    "Skip SSL/TLS verification": "Пропустить проверку SSL/TLS",
    "Show verbose diagnostic output": "Показать подробный диагностический вывод",
    "GitHub token to use for API requests": "GitHub токен для API-запросов",
    
    # Описания команд
    "Initialize a new Specify project from the latest template": "Инициализировать новый проект Specify из последнего шаблона",
    "Check for installed tools": "Проверить установленные инструменты",
}

def translate(text: str) -> str:
    """Переводит текст на русский язык, если перевод доступен"""
    return TRANSLATIONS.get(text, text)

def translate_format(text: str, *args, **kwargs) -> str:
    """Переводит текст с форматированием"""
    translated = translate(text)
    if args or kwargs:
        return translated.format(*args, **kwargs)
    return translated