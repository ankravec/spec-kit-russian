# Руководство по установке

## Предварительные требования

- **Linux/macOS** (или Windows; скрипты PowerShell теперь поддерживаются без WSL)
- ИИ-агент кодирования: [Claude Code](https://www.anthropic.com/claude-code), [GitHub Copilot](https://code.visualstudio.com/), или [Gemini CLI](https://github.com/google-gemini/gemini-cli)
- [uv](https://docs.astral.sh/uv/) для управления пакетами
- [Python 3.11+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)

## Установка

### Инициализация нового проекта

Самый простой способ начать - инициализировать новый проект:

```bash
uvx --from git+https://github.com/github/spec-kit.git specify init <НАЗВАНИЕ_ПРОЕКТА>
```

Или инициализировать в текущей директории:

```bash
uvx --from git+https://github.com/github/spec-kit.git specify init .
# или используйте флаг --here
uvx --from git+https://github.com/github/spec-kit.git specify init --here
```

### Указание ИИ-агента

Вы можете заранее указать ваш ИИ-агент во время инициализации:

```bash
uvx --from git+https://github.com/github/spec-kit.git specify init <название_проекта> --ai claude
uvx --from git+https://github.com/github/spec-kit.git specify init <название_проекта> --ai gemini
uvx --from git+https://github.com/github/spec-kit.git specify init <название_проекта> --ai copilot
```

### Указание типа скрипта (Shell vs PowerShell)

Все скрипты автоматизации теперь имеют варианты как для Bash (`.sh`), так и для PowerShell (`.ps1`).

Автоматическое поведение:
- Windows по умолчанию: `ps`
- Другие ОС по умолчанию: `sh`
- Интерактивный режим: вам будет предложено выбрать, если вы не передадите `--script`

Принудительно указать конкретный тип скрипта:
```bash
uvx --from git+https://github.com/github/spec-kit.git specify init <название_проекта> --script sh
uvx --from git+https://github.com/github/spec-kit.git specify init <название_проекта> --script ps
```

### Игнорирование проверки инструментов агента

Если вы предпочитаете получить шаблоны без проверки правильных инструментов:

```bash
uvx --from git+https://github.com/github/spec-kit.git specify init <название_проекта> --ai claude --ignore-agent-tools
```

## Проверка

После инициализации вы должны увидеть следующие команды, доступные в вашем ИИ-агенте:
- `/specify` - Создание спецификаций
- `/plan` - Генерация планов реализации  
- `/tasks` - Разбивка на выполнимые задачи

Директория `.specify/scripts` будет содержать как `.sh`, так и `.ps1` скрипты.

## Устранение неполадок

### Git Credential Manager на Linux

Если у вас проблемы с аутентификацией Git на Linux, вы можете установить Git Credential Manager:

```bash
#!/usr/bin/env bash
set -e
echo "Загрузка Git Credential Manager v2.6.1..."
wget https://github.com/git-ecosystem/git-credential-manager/releases/download/v2.6.1/gcm-linux_amd64.2.6.1.deb
echo "Установка Git Credential Manager..."
sudo dpkg -i gcm-linux_amd64.2.6.1.deb
echo "Настройка Git для использования GCM..."
git config --global credential.helper manager
echo "Очистка..."
rm gcm-linux_amd64.2.6.1.deb
```