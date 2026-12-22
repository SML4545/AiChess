# ♞ ChessCore

Веб-платформа для игры в шахматы с рейтинговой системой, сохранением истории партий в форматах и модулем анализа ходов на базе машинного обучения.
---


## 🚀 Установка и запуск на Ubuntu/Debian Linux

1) Переходим в директорию, где хотим создать проект (cd директория).
2) В этой же директории копируем репозиторий к себе (git clone "https://github.com/SML4545/AiChess")
3) Скачиваем пакет для установки виртуального окружения, если ещё не установлен
   (sudo apt update && sudo apt install -y python3-venv)
4) Устанавливаем виртуальное окружение в папке с проектом (python3 -m venv .venv)
5) Активируем виртуальное окружение (source .venv/bin/activate)
6) Устанавливаем библиотеки в venv (pip install -r requirements.txt)
7) Создаём в папке с проектом файл .env и заполняем его. (Шаблон заполнения ниже)
8) (По желанию) Создаём в проекте папку .vscode и создаём в этой папке файл settings.json и заполняем его (Шаблон ниже)


## Шаблон .env:
```bash
host=localhost
port=5432
dbname=имя_вашей_базы
username=postgres
password=ваш_пароль_от_базы
```

# Шаблон settings.json
```bash
{
    "python-envs.defaultEnvManager": "ms-python.python:venv",
    "python.terminal.useEnvFile": true,


    
    "terminal.integrated.env.linux": {
        "PYTHONPATH": "${workspaceFolder}"
    },
    "terminal.integrated.env.osx": {
        "PYTHONPATH": "${workspaceFolder}"
    },
    "terminal.integrated.env.windows": {
        "PYTHONPATH": "${workspaceFolder}"
    },
    "python.analysis.extraPaths": [
        "${workspaceFolder}"
    ]

}
```
