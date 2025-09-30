#!/bin/bash

# Скрипт для локальной инициализации проекта с русскими шаблонами

if [ -z "$1" ]; then
    echo "Использование: ./init-local.sh <имя-проекта>"
    echo "Пример: ./init-local.sh мой-проект"
    exit 1
fi

PROJECT_NAME="$1"

echo "🚀 Создание проекта '$PROJECT_NAME' с русскими шаблонами..."

# Создать директорию проекта
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

# Создать структуру .specify
mkdir -p .specify/{memory,scripts,templates}

# Скопировать русские шаблоны
cp ../templates/*.md .specify/templates/
cp ../memory/*.md .specify/memory/
cp -r ../scripts/* .specify/scripts/

# Создать базовый README
cat > README.md << 'EOF'
# Проект [ИМЯ_ПРОЕКТА]

Этот проект создан с помощью Spec Kit - набора инструментов для спецификационно-ориентированной разработки.

## Быстрый старт

1. Запустите ваш ИИ-агент кодирования
2. Используйте команды СОР:
   - `/constitution` - Установите принципы проекта
   - `/specify` - Создайте спецификацию функции
   - `/plan` - Создайте план реализации
   - `/tasks` - Разбейте на задачи
   - `/implement` - Реализуйте функцию

## Документация

- [Полная методология](https://github.com/github/spec-kit)
- [Быстрый старт](./docs/quickstart.md)
- [Шаблоны](./.specify/templates/)

---

*Создано с помощью Spec Kit*
EOF

# Инициализировать git репозиторий
git init
git add .
git commit -m "Начальный коммит с русскими шаблонами Spec Kit"

echo "✅ Проект '$PROJECT_NAME' создан успешно!"
echo ""
echo "📋 Следующие шаги:"
echo "1. cd $PROJECT_NAME"
echo "2. Запустите ваш ИИ-агент кодирования"
echo "3. Начните с команды /constitution"
echo ""
echo "📁 Созданные файлы:"
echo "- README.md (на русском)"
echo "- .specify/templates/ (русские шаблоны)"
echo "- .specify/memory/ (русская конституция)"
echo "- .specify/scripts/ (скрипты)"