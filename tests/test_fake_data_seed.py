import os
import unittest
from unittest.mock import patch

import sql.gerar_dados_ficticios as seed_module


class FakeDataSeedConnectionTests(unittest.TestCase):
    def test_prefere_database_url_quando_configurada(self):
        with (
            patch.dict(
                os.environ,
                {
                    "DATABASE_URL": "postgresql://test/neon",
                    "DB_HOST": "ignored",
                    "DB_NAME": "ignored",
                    "DB_USER": "ignored",
                    "DB_PASSWORD": "ignored",
                },
                clear=True,
            ),
            patch.object(seed_module.psycopg2, "connect") as connect,
        ):
            seed_module.criar_conexao()

        connect.assert_called_once_with("postgresql://test/neon")

    def test_aceita_configuracao_db_local(self):
        configuracao = {
            "DB_HOST": "localhost",
            "DB_NAME": "uber2",
            "DB_USER": "usuario",
            "DB_PASSWORD": "senha",
        }
        with (
            patch.dict(os.environ, configuracao, clear=True),
            patch.object(seed_module.psycopg2, "connect") as connect,
        ):
            seed_module.criar_conexao()

        connect.assert_called_once_with(
            host="localhost",
            dbname="uber2",
            user="usuario",
            password="senha",
        )

    def test_informa_quando_nao_ha_configuracao_do_banco(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "DATABASE_URL"):
                seed_module.criar_conexao()


if __name__ == "__main__":
    unittest.main()
