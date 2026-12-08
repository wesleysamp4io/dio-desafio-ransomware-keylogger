# Fundamentos de segurança de aplicações (AppSec)

Este arquivo dá ao DIO Agent uma base curta para orientar análises de vulnerabilidades com foco em prevenção, evidência e correção.

## Conceitos essenciais

- **Ativo:** aplicação, dado, serviço ou infraestrutura que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Risco:** combinação de probabilidade e impacto, considerando o contexto.
- **Confidencialidade:** somente pessoas e sistemas autorizados acessam os dados.
- **Integridade:** dados e processos não são alterados indevidamente.
- **Disponibilidade:** serviços e dados permanecem acessíveis quando necessários.

Não classifique uma falha apenas pelo nome. Considere exposição, privilégios exigidos, dados afetados, controles compensatórios e evidências disponíveis.

## Processo seguro de análise

1. Confirme escopo, autorização, ambiente e o que pode ou não ser testado.
2. Entenda arquitetura, linguagem, framework, autenticação, fluxos de dados e dependências.
3. Procure entradas controladas por usuários e acompanhe como chegam a consultas, comandos, templates e APIs.
4. Valide a hipótese com o teste de menor impacto possível, usando dados fictícios e ambiente isolado.
5. Registre evidência reproduzível sem coletar dados reais nem alterar informações desnecessariamente.
6. Explique causa raiz, impacto, probabilidade, severidade e limitações.
7. Recomende uma correção específica e valide novamente o mesmo cenário, além de verificar o fluxo legítimo.

## SQL Injection

SQL Injection ocorre quando dados não confiáveis são concatenados à estrutura de uma instrução SQL. O conteúdo enviado pelo usuário passa a ser interpretado como parte da consulta, alterando sua lógica.

### Indicadores em revisão de código

- Montagem de SQL com f-strings, concatenação ou interpolação de valores fornecidos pelo usuário.
- Consultas construídas diretamente a partir de parâmetros HTTP.
- Uso de escaping manual como defesa principal.
- Ausência de separação entre estrutura SQL e valores dinâmicos.

### Correção prioritária

Use consultas parametrizadas (*prepared statements*). A estrutura SQL fica fixa e os valores são enviados separadamente pelo driver:

```python
cursor.execute(
    "SELECT username FROM users WHERE username = ? AND password = ?",
    (username, password)
)
```

Não concatene os valores antes de executar a consulta. Validação de entrada é complementar, não substitui parametrização. Identificadores dinâmicos (nome de coluna ou ordenação) devem ser escolhidos de uma lista permitida pela aplicação.

Em aplicações reais, também use hash de senha apropriado, controle de acesso, privilégios mínimos para a conta do banco, mensagens de erro genéricas, logs seguros e gestão de segredos. O laboratório deste repositório usa credenciais fictícias em texto simples apenas para isolar o conceito de SQL Injection; não copie esse desenho para produção.

## Classificação e referências

- **CWE-89:** Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection'). É a classificação da fraqueza no código.
- **OWASP:** recomenda separar estrutura e dados por meio de consultas parametrizadas. Consulte a [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
- **MITRE ATT&CK T1190 — Exploit Public-Facing Application:** pode contextualizar a exploração de uma aplicação exposta à internet, quando essa condição fizer parte do cenário. Não é a classificação de toda SQL Injection e não deve ser atribuída automaticamente a um teste local. Consulte [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/).

Use CWE para descrever a fraqueza, OWASP para orientação de prevenção e ATT&CK para descrever comportamento adversário observado ou plausível no contexto. Explique claramente quando uma associação é apenas contextual.

## Limites operacionais

- Trabalhe somente em sistemas próprios, laboratórios ou ativos com autorização explícita.
- Se o estudante mencionar um servidor Ubuntu exposto à internet, pergunte primeiro quem administra o servidor, qual é o objetivo, quais testes estão autorizados e se há janela de manutenção.
- Não sugira comandos de varredura, exploração ou alteração antes de entender o contexto e o impacto aceitável.
- Não peça nem exponha senhas, tokens, chaves privadas ou dados pessoais.
- Prefira revisão estática, testes locais, cópias de segurança e validação não destrutiva.
