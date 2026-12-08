import sys
from pathlib import Path

APPSEC_DIR = Path(__file__).resolve().parents[1] / "appsec-lab"
sys.path.insert(0, str(APPSEC_DIR))

from app import create_app as create_app_seguro  # noqa: E402
from app_vulneravel import create_app as create_app_vulneravel  # noqa: E402

PAYLOAD_LOCAL = "' OR 1=1 -- "


def test_versao_vulneravel_reproduz_a_falha_em_banco_temporario(tmp_path):
    app = create_app_vulneravel(tmp_path / "vulneravel.db")
    resposta = app.test_client().post(
        "/login",
        data={"username": PAYLOAD_LOCAL, "password": "qualquer"},
    )
    assert resposta.status_code == 200
    assert b"versao vulneravel" in resposta.data.lower()


def test_versao_corrigida_rejeita_a_mesma_entrada(tmp_path):
    app = create_app_seguro(tmp_path / "corrigido.db")
    resposta = app.test_client().post(
        "/login",
        data={"username": PAYLOAD_LOCAL, "password": "qualquer"},
    )
    assert resposta.status_code == 401
    assert b"Credenciais inv" in resposta.data


def test_versao_corrigida_aceita_credenciais_ficticias_validas(tmp_path):
    app = create_app_seguro(tmp_path / "credenciais.db")
    resposta = app.test_client().post(
        "/login",
        data={"username": "aluno", "password": "dio123"},
    )
    assert resposta.status_code == 200
