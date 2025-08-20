import pytest
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait

def test_login_invalido(driver):
    login = LoginPage(driver)
    login.open_login()
    login.login("usuario@teste.com", "senha_errada")
    
    mensagem = login.get_error_message()
    assert "Usuário ou senha inválido." in mensagem
    assert "Tente novamente" in mensagem

def test_login_valido(driver, usuario_cadastrado):
    login = LoginPage(driver)
    login.open_login()
    login.login(usuario_cadastrado["email"], usuario_cadastrado["senha"])

    screenshot_path = "reports/screenshots/test_login_valido.png"

    try:
        # espera até que a URL contenha "/home"
        WebDriverWait(driver, 10).until(
            lambda d: "/home" in d.current_url
        )

        # se chegou aqui, login deu certo → tira screenshot de sucesso
        driver.save_screenshot(screenshot_path)
        print(f"✅ Screenshot de sucesso salvo em {screenshot_path}")

    except Exception as e:
        # se falhou, captura também
        driver.save_screenshot(screenshot_path.replace(".png", "_erro.png"))
        print("❌ Falha no login válido")
        print("URL atual:", driver.current_url)
        print("Mensagem modal:", login.get_error_message())
        raise e

    # assert final
    assert driver.current_url == "https://bugbank.netlify.app/home"
