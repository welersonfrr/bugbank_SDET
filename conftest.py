import pytest
import os
from selenium import webdriver
from config import config
from pages.register_page import RegisterPage

@pytest.fixture
def driver():
    if config.BROWSER == "chrome":
        driver = webdriver.Chrome()
    elif config.BROWSER == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError("Navegador não suportado!")

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def usuario_cadastrado(driver):
    """Garante que o usuário existe antes de usar"""
    register = RegisterPage(driver)
    register.open_register()
    register.register("usuario@teste.com", "teste", "senha_correta")
    
    mensagem = register.get_success_message()
    assert "criada com sucesso" in mensagem

    return {"email": "usuario@teste.com", "senha": "senha_correta"}


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        driver = item.funcargs.get("driver", None)
        if driver is not None:
            # garante que a pasta existe
            screenshots_dir = os.path.join("reports", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)

            status = "sucesso" if report.passed else "erro"
            screenshot_path = os.path.join(screenshots_dir, f"{item.name}_{status}.png")

            driver.save_screenshot(screenshot_path)

            if hasattr(report, "extra"):
                pytest_html = item.config.pluginmanager.getplugin("html")
                report.extra.append(pytest_html.extras.image(screenshot_path))