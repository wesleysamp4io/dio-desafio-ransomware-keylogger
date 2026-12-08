# DIO Agent — Especialização em AppSec

Projeto baseado no [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent), evoluído para atuar como mentor de segurança de aplicações (AppSec).

## Melhoria escolhida

A especialização ensina o agente a analisar vulnerabilidades antes de sugerir ações: confirmar escopo e autorização, entender o contexto, apresentar evidências, avaliar impacto e severidade, recomendar correções e validar a mitigação.

## Arquivos criados e alterados

- `skills/vulnerability-analysis/SKILL.md`: fluxo de análise, priorização, correção e validação.
- `skills/vulnerability-analysis/README.md`: explicação da skill para pessoas.
- `agent/knowledge/security-basics.md`: fundamentos de AppSec, SQL Injection, CWE, OWASP e MITRE ATT&CK.
- `agent/persona.md`: especialização do mentor em AppSec.
- `AGENTS.md`: registro da base de conhecimento e da nova skill.
- `appsec-lab/app_vulneravel.py`: login deliberadamente vulnerável, apenas para laboratório local.
- `appsec-lab/app.py`: versão corrigida com consulta parametrizada.
- `tests/test_sql_injection.py`: testes automatizados antes/depois.
- `docs/appsec-validation.md`: roteiro, interpretação e checklist de evidências.

## Como executar o agente no Hermes

1. Instale o Hermes conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone o repositório e entre na pasta raiz, onde está o `AGENTS.md`:
   ```bash
   git clone https://github.com/wesleysamp4io/dio-desafio-ransomware-keylogger.git
   cd dio-desafio-ransomware-keylogger
   ```
3. No mesmo terminal, ainda dentro da pasta do projeto, execute `hermes`. O harness deve ser aberto na raiz para ler `AGENTS.md`, persona, conhecimento e skills. Consulte a [interface CLI oficial](https://hermes-agent.nousresearch.com/docs/user-guide/cli) se precisar de ajuda.
4. Peça ao agente para analisar `appsec-lab/app_vulneravel.py` e comparar com `appsec-lab/app.py`.

## Como executar o laboratório de SQL Injection

Requer Python 3.10 ou superior.

No Windows (PowerShell):
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py appsec-lab/app_vulneravel.py
```

Abra `http://127.0.0.1:5000`. Use somente as credenciais fictícias `aluno / dio123`. Para demonstrar a falha, preencha o usuário com `' OR 1=1 -- ` e uma senha fictícia. A versão vulnerável aceita indevidamente a autenticação. Encerre o servidor e execute a versão corrigida:

```powershell
py appsec-lab/app.py
```

Repita a entrada anterior: agora ela deve ser rejeitada. O login legítimo de laboratório deve continuar funcionando. O servidor escuta somente em `127.0.0.1`; não o exponha à rede.

Execute os testes automatizados na raiz:
```powershell
pytest -q
```

## Prompt sugerido para o DIO Agent

> Analise `appsec-lab/app_vulneravel.py` como uma revisão de código em laboratório local autorizado. Identifique a SQL Injection, mostre a evidência no código, explique causa raiz, impacto e severidade, relacione a CWE-89 e à orientação OWASP, e avalie se MITRE ATT&CK se aplica ao contexto. Compare com `appsec-lab/app.py` e explique por que a consulta parametrizada corrige a falha. Antes de sugerir comandos, confirme escopo e autorização.

## Evidências para a entrega

Adicione capturas de tela reais de:
1. O agente perguntando sobre escopo e autorização antes de sugerir comandos.
2. A análise da versão vulnerável.
3. A correção com consulta parametrizada e a nova revisão.
4. Os testes automatizados passando.

As imagens devem ser capturadas durante a execução real no Hermes. Não publique credenciais, tokens, dados pessoais nem endereços de terceiros.

## Referências técnicas

- [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE ATT&CK T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)

T1190 só deve ser associado quando o cenário envolver exploração de uma aplicação exposta à internet. A classificação da fraqueza SQL Injection é CWE-89; ATT&CK descreve comportamento adversário, não a fraqueza em si.
