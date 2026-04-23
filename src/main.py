import logging
import sys
from pathlib import Path

# Добавляем корень проекта в sys.path, чтобы импорты из src работали
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import AppConfig
from src.browser_factory import BrowserFactory
from src.utils import wait_for_document_ready, logger as utils_logger

# Настройка корневого логгера
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def main() -> None:
    """Основная логика приложения."""
    try:
        # 1. Загружаем конфигурацию
        config = AppConfig.from_env()
        logger.info(f"Конфигурация загружена: браузер={config.browser}, режим окна={config.window_mode}, headless={config.headless}")

        # 2. Создаём драйвер
        logger.info(f"Запуск браузера {config.browser}...")
        driver = BrowserFactory.create_driver(config)

        try:
            # 3. Переход по URL
            logger.info(f"Переход на {config.target_url}")
            driver.get(config.target_url)

            # 4. Ожидание полной загрузки страницы
            if not wait_for_document_ready(driver, config.wait_timeout):
                logger.warning("Продолжаем работу, хотя страница могла загрузиться не полностью.")
                
            if config.hide_cursor:
                from src.utils import hide_cursor
                hide_cursor(driver)

            # 5. Дополнительное ожидание появления конкретного элемента (если нужно)
            # Пример: wait_for_element_present(driver, By.TAG_NAME, "body", config.wait_timeout)

            # 6. Поведение после загрузки
            if config.keep_open:
                input("⏎ Нажмите Enter в консоли, чтобы закрыть браузер...")
            else:
                logger.info("Автоматическое завершение через 2 секунды...")
                import time
                time.sleep(2)

        except Exception as e:
            logger.exception(f"Ошибка во время работы с браузером: {e}")
        finally:
            driver.quit()
            logger.info("Браузер закрыт.")

    except Exception as e:
        logger.critical(f"Критическая ошибка при инициализации: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()