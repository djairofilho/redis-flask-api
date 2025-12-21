import pytest
from src.models.sqlite.settings.connection import SqliteConnectionHandler
from src.models.sqlite.repository.products_repository import ProductsRepository

conn_handle = SqliteConnectionHandler()
conn = conn_handle.connect()

# Testes de integração

@pytest.mark.skip(reason="Teste de integração com banco de dados SQLite")
def test_insert_product():
    repo = ProductsRepository(conn)

    name = "algumaCoisa"
    price = 12.34
    quantity = 5
    repo.insert_product(name, price, quantity)

@pytest.mark.skip(reason="Teste de integração com banco de dados SQLite")
def test_find_product():
    repo = ProductsRepository(conn)

    name = "algumaCoisa"
    response = repo.find_product_by_name(name)

    assert response is not None
    assert response[1] == name