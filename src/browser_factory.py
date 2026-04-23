from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from src.config import AppConfig


class BrowserFactory:
    """Создаёт и настраивает экземпляр WebDriver в зависимости от конфигурации."""

    @staticmethod
    def _setup_chrome_options(config: AppConfig) -> webdriver.ChromeOptions:
        options = webdriver.ChromeOptions()

        # Скрываем автоматизацию
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_argument("--disable-blink-features=AutomationControlled")

        # Режим окна
        if config.window_mode == "kiosk":
            options.add_argument("--kiosk")
        elif config.window_mode == "fullscreen":
            options.add_argument("--start-fullscreen")
        elif config.window_mode == "maximized":
            options.add_argument("--start-maximized")
        # 'normal' — ничего не добавляем

        if config.headless:
            options.add_argument("--headless=new")  # новый headless-режим Chrome

        return options

    @staticmethod
    def _setup_firefox_options(config: AppConfig) -> webdriver.FirefoxOptions:
        options = webdriver.FirefoxOptions()

        # Скрываем следы автоматизации
        options.set_preference("dom.webdriver.enabled", False)
        options.set_preference("useAutomationExtension", False)

        # Режим окна
        if config.window_mode == "kiosk":
            options.add_argument("--kiosk")
        elif config.window_mode == "fullscreen":
            # Firefox не имеет прямого --start-fullscreen, но можно через preference
            options.set_preference("browser.startup.fullscreen", True)
        elif config.window_mode == "maximized":
            options.add_argument("--start-maximized")

        if config.headless:
            options.add_argument("--headless")

        return options

    @classmethod
    def create_driver(cls, config: AppConfig) -> webdriver.Remote:
        """
        Создаёт и возвращает WebDriver для заданного браузера.
        Возвращаемый тип webdriver.Remote подходит и для Chrome, и для Firefox.
        """
        try:
            if config.browser == "chrome":
                service = ChromeService(ChromeDriverManager().install())
                options = cls._setup_chrome_options(config)
                driver = webdriver.Chrome(service=service, options=options)
            elif config.browser == "firefox":
                service = FirefoxService(GeckoDriverManager().install())
                options = cls._setup_firefox_options(config)
                driver = webdriver.Firefox(service=service, options=options)
            else:
                raise RuntimeError(f"Неожиданное значение browser: {config.browser}")

            return driver
        except Exception as e:
            raise RuntimeError(f"Не удалось инициализировать WebDriver: {e}") from e