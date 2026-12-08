# Desafio DIO - Simulando malware em Python e aprendendo a se proteger

Projeto educacional desenvolvido em ambiente local e controlado para estudar conceitos de ransomware, keylogger e medidas de defesa.

## Escopo e seguranca

- O ransomware simulado atua somente sobre `malware/test_files/laboratorio/arquivos/exemplo.txt`.
- A criptografia gera uma copia `.encrypted`; o arquivo original nao e alterado.
- A descriptografia salva uma copia restaurada em outra pasta e compara os bytes com o original.
- A mensagem de resgate e explicitamente identificada como simulacao, sem cobranca ou contato externo.
- O keylogger e uma demonstracao transparente: registra somente uma frase digitada voluntariamente em um prompt. Nao captura teclas de outros programas nem executa oculto.
- Furtividade e envio automatico por e-mail sao analisados conceitualmente na documentacao, sem implementar coleta oculta ou exfiltracao.

## Requisitos

- Python 3.10 ou superior
- Biblioteca `cryptography`

Instale a dependencia:

```bash
python -m pip install -r requirements.txt
```

## 1. Executar a simulacao de ransomware

No terminal, a partir da pasta raiz do repositorio:

```bash
python malware/test_files/ransomware.py
```

No menu:

1. Escolha `1` para criptografar uma copia do arquivo de teste e gerar a mensagem demonstrativa.
2. Escolha `2` para descriptografar a copia em `laboratorio/restaurados` e conferir a integridade.
3. Escolha `0` para sair.

A chave e armazenada em `malware/test_files/laboratorio/chave.key`. Preserve essa chave para conseguir descriptografar a copia gerada.

## 2. Executar a demonstracao de entrada digitada

```bash
python malware/test_files/keylogger_simulado.py
```

Confirme com `s` e digite uma frase ficticia. O registro sera salvo localmente em `malware/test_files/laboratorio/keylogger/registro_de_teste.txt`.

## 3. Documentacao

- `documentacao/analise_keylogger.md`: funcionamento, riscos, analise conceitual de furtividade e envio por e-mail, e protecao.
- `documentacao/medidas_de_defesa.md`: antivirus, firewall, sandboxing, backups, conscientizacao e resposta inicial.

## Arquivos gerados durante a execucao

Os arquivos gerados no laboratorio (chave, copia criptografada, copia restaurada, mensagem e registro de teste) sao artefatos locais e nao devem ser publicados no GitHub. O `.gitignore` evita adiciona-los ao repositorio.

## Conclusao

O projeto demonstra o ciclo basico de criptografia e restauracao de um arquivo de teste, registra uma entrada voluntaria para explicar o conceito de keylogger e documenta riscos e medidas de defesa. Foi mantido um escopo controlado para evitar captura oculta ou transmissao de dados reais.
