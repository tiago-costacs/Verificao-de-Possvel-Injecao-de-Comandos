# O objetivo é identificar se o comando fornecido contém caracteres frequentemente utilizados para executar múltiplos comandos de forma encadeada ou maliciosa, como ;, &, |, e $. A seguir, você encontrará as regras de detecção e os critérios para marcar um comando como suspeito:

O comando será considerado suspeito se contiver qualquer um dos seguintes caracteres: ;, &, |, ou $.
Se o comando contiver qualquer um desses caracteres, será considerado suspeito e o sistema deve alertar sobre um possível risco de injeção de comando.
Com isso, o sistema deve garantir que comandos potencialmente maliciosos sejam identificados, alertando os usuários ou equipes de segurança sobre tentativas de exploração do sistema.
