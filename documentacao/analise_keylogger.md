# Keylogger: funcionamento, riscos e demonstracao segura

## O que e

Um keylogger e um programa que registra entradas feitas pelo teclado. Dependendo de como e utilizado, pode capturar senhas, mensagens, dados pessoais e informacoes corporativas.

## Demonstracao realizada

O arquivo `malware/test_files/keylogger_simulado.py` demonstra o registro em um arquivo `.txt` de uma frase ficticia digitada voluntariamente em um prompt visivel. O usuario confirma a acao antes do registro. O programa nao intercepta teclas de outros aplicativos, nao opera em segundo plano e nao envia dados pela rede.

## Furtividade e envio por e-mail: analise conceitual

Um keylogger malicioso pode tentar ocultar sua execucao e transmitir registros para um operador externo. A furtividade dificulta a identificacao pelo usuario; o envio por e-mail pode provocar vazamento de credenciais e dados pessoais. Esses comportamentos sao tratados aqui apenas conceitualmente: nao foram implementados, pois criariam um coletor oculto e um mecanismo de exfiltracao de dados.

## Como se proteger

- Baixar programas somente de fontes confiaveis e evitar anexos inesperados.
- Manter sistema operacional, navegador e aplicativos atualizados.
- Utilizar antivirus/EDR e firewall ativos.
- Usar autenticacao multifator e senhas exclusivas, preferencialmente com gerenciador.
- Restringir privilegios de usuario e revisar aplicativos que iniciam com o sistema.
- Em organizacoes, monitorar comportamentos suspeitos e trafego de saida.
- Em caso de suspeita, desconectar o dispositivo da rede e acionar o suporte responsavel.
