import pytest
from pages.register_page import RegisterPage

def test_register_page(driver):
    register = RegisterPage(driver)
    register.open_register()
    register.register("usuario@teste.com", "teste", "senha_correta")

    mensagem = register.get_success_message()
    assert "criada com sucesso" in mensagem