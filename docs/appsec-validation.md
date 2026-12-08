# Validação do laboratório AppSec

## Objetivo

Comparar um login deliberadamente vulnerável com a versão corrigida por consulta parametrizada. Todo o teste usa SQLite, credenciais fictícias, banco temporário nos testes e servidor limitado a `127.0.0.1`.

## Reproduzir a falha localmente

1. Instale as dependências com `python -m pip install -r requirements.txt`.
2. Inicie `python appsec-lab/app_vulneravel.py`.
3. Abra `http://127.0.0.1:5000`.
4. No usuário, use a entrada de teste `' OR 1=1 -- ` e qualquer senha fictícia. A aplicação vulnerável aceita indevidamente a autenticação.
5. Encerre o servidor.

A causa é a interpolação dos campos enviados pelo formulário dentro da instrução SQL.

## Verificar a correção

1. Inicie `python appsec-lab/app.py`.
2. Repita o mesmo teste. A aplicação deve responder com credenciais inválidas.
3. Teste as credenciais fictícias `aluno / dio123`; o login válido deve continuar funcionando.
4. Execute `pytest -q` na raiz do projeto. Os testes automatizados cobrem a demonstração vulnerável, a rejeição do mesmo dado na versão corrigida e o login legítimo.

## Interpretação do achado

- Fraqueza: CWE-89 (SQL Injection).
- Correção principal: consulta parametrizada, que mantém dados fora da estrutura SQL.
- MITRE ATT&CK: T1190 pode contextualizar exploração de aplicação exposta à internet, quando essa condição existir. O teste local não prova exposição externa nem atividade adversária real.

## Evidências visuais para anexar

Capture telas reais do Hermes e do terminal mostrando:
- o agente perguntando sobre autorização, escopo e ambiente;
- a análise do código vulnerável;
- a recomendação de consulta parametrizada;
- a revisão da versão corrigida;
- os testes automatizados concluídos.

Não inclua credenciais reais, tokens, dados pessoais nem endereços de terceiros.
