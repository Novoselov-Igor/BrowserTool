# Browser Tool

Утилита для автоматического открытия веб-страниц в браузере с заданными настройками.  
Поддерживает Chrome и Firefox, настройку через `.env`, различные режимы окна (kiosk, fullscreen, maximized), ожидание полной загрузки страницы.

## Возможности

- Открытие любого URL (например, для демонстрации, киосков, мониторинга).
- Выбор браузера: Chrome или Firefox.
- Режимы окна: обычное, развёрнутое (`maximized`), полноэкранное (`fullscreen`), киоск (`kiosk` — без рамок).
- Headless-режим (без графического интерфейса).
- Гибкая настройка через файл `.env` (без правки кода).
- Ожидание полной загрузки страницы (`document.readyState`).
- Возможность оставить браузер открытым до нажатия Enter в консоли.

## Установка и запуск из исходников

### 1. Клонируйте репозиторий
git clone https://github.com/Novoselov-Igor/BrowserTool.git
cd BrowserTool

### 2. Создайте и активируйте виртуальное окружение

### Windows:
```
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS:
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Установите зависимости
```
pip install -r requirements.txt
```

### 4. Настройте переменные окружения
Скопируйте пример конфигурации:
```
copy .env.example .env   # Windows
cp .env.example .env     # Linux/macOS
```

### 5. Запустите скрипт
```
python src/main.py
```

---
*Проект создан под внутреннюю задачу и, вероятно, не будет развиваться далее.*
