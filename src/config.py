import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


def get_env_path() -> Path:
    """
    Возвращает путь к файлу .env, который находится рядом с исполняемым файлом.
    - При запуске из .exe: ищет .env в папке, где лежит BrowserTool.exe
    - При запуске python main.py: ищет .env в корне проекта (на уровень выше src/)
    """
    if getattr(sys, 'frozen', False):
        # Запущено из собранного .exe (PyInstaller)
        base_dir = Path(sys.executable).parent
    else:
        # Запущено из исходного кода (python main.py)
        # Предполагаем, что .env лежит в корне проекта (на уровень выше src/)
        base_dir = Path(__file__).parent.parent
    return base_dir / ".env"


@dataclass(frozen=True)
class AppConfig:
    """Неизменяемая конфигурация приложения."""
    target_url: str
    wait_timeout: int
    browser: str
    window_mode: str          # 'kiosk', 'fullscreen', 'maximized', 'normal'
    keep_open: bool
    headless: bool            # опционально: запуск без GUI
    hide_cursor: bool

    @classmethod
    def from_env(cls, env_path: Optional[Path] = None) -> "AppConfig":
        """
        Загружает переменные из .env и возвращает экземпляр конфигурации.
        Если env_path не указан, путь определяется автоматически через get_env_path().
        """
        if env_path is None:
            env_path = get_env_path()
        
        # Загружаем переменные из .env файла
        load_dotenv(dotenv_path=env_path)

        # Читаем переменные с значениями по умолчанию
        target_url = os.getenv("TARGET_URL", "https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        wait_timeout = int(os.getenv("WAIT_TIMEOUT", "10"))
        browser = os.getenv("BROWSER", "chrome").lower()
        window_mode = os.getenv("WINDOW_MODE", "maximized").lower()
        keep_open = os.getenv("KEEP_OPEN", "true").lower() == "true"
        headless = os.getenv("HEADLESS", "false").lower() == "true"
        hide_cursor=os.getenv("HIDE_CURSOR", "false").lower() == "true"

        # Валидация
        if browser not in ("chrome", "firefox"):
            raise ValueError(f"Неподдерживаемый браузер: {browser}. Допустимо: chrome, firefox")
        if window_mode not in ("kiosk", "fullscreen", "maximized", "normal"):
            raise ValueError(f"Некорректный window_mode: {window_mode}. Допустимо: kiosk, fullscreen, maximized, normal")

        return cls(
            target_url=target_url,
            wait_timeout=wait_timeout,
            browser=browser,
            window_mode=window_mode,
            keep_open=keep_open,
            headless=headless,
            hide_cursor = hide_cursor
        )