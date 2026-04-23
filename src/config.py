import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


@dataclass(frozen=True)
class AppConfig:
    """Неизменяемая конфигурация приложения."""
    target_url: str
    wait_timeout: int
    browser: str
    window_mode: str          # 'kiosk', 'fullscreen', 'maximized', 'normal'
    keep_open: bool
    headless: bool            # опционально: запуск без GUI

    @classmethod
    def from_env(cls, env_path: Optional[Path] = None) -> "AppConfig":
        """
        Загружает переменные из .env и возвращает экземпляр конфигурации.
        Если env_path не указан, ищет .env в родительской директории (на уровень выше src/).
        """
        if env_path is None:
            # По умолчанию .env лежит на уровень выше папки src
            env_path = Path(__file__).parent.parent / ".env"
        load_dotenv(dotenv_path=env_path)

        target_url = os.getenv("TARGET_URL", "https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        wait_timeout = int(os.getenv("WAIT_TIMEOUT", "10"))
        browser = os.getenv("BROWSER", "chrome").lower()
        window_mode = os.getenv("WINDOW_MODE", "maximized").lower()
        keep_open = os.getenv("KEEP_OPEN", "true").lower() == "true"
        headless = os.getenv("HEADLESS", "false").lower() == "true"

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
        )