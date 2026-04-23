import logging
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

logger = logging.getLogger(__name__)


def wait_for_document_ready(driver: webdriver.Remote, timeout: int) -> bool:
    """
    Ожидает, пока document.readyState станет 'complete'.
    Возвращает True, если успешно, иначе False.
    """
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        logger.info("Страница полностью загружена (readyState complete).")
        return True
    except TimeoutException:
        logger.warning(f"Превышено время ожидания ({timeout} сек) загрузки страницы.")
        return False


def wait_for_element_present(driver: webdriver.Remote, by: str, value: str, timeout: int) -> bool:
    """
    Ожидает появления элемента на странице.
    """
    try:
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
        logger.debug(f"Элемент {by}={value} появился.")
        return True
    except TimeoutException:
        logger.warning(f"Элемент {by}={value} не появился за {timeout} сек.")
        return False
    
def hide_cursor(driver: webdriver.Remote) -> None:
    """
    Скрывает курсор мыши на всей странице путём вставки глобального CSS-правила.
    Если страница обновится или перейдёт на другой URL, скрытие сбросится —
    нужно вызывать функцию повторно.
    """
    script = """
        (function() {
            // Проверяем, не добавлен ли уже стиль
            if (document.getElementById('__hidden_cursor_style')) return;
            var style = document.createElement('style');
            style.id = '__hidden_cursor_style';
            style.innerHTML = '* { cursor: none !important; }';
            document.head.appendChild(style);
        })();
    """
    driver.execute_script(script)
    logger.info("Курсор скрыт через CSS-правило.")