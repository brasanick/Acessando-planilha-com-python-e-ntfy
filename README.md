# ntfy Listener

Script que escuta mensagens enviadas pelo app [ntfy](https://ntfy.sh) no celular e executa uma ação diferente no computador dependendo do conteúdo recebido.

## Como funciona

1. No celular, instale o app **ntfy** e se inscreva no mesmo tópico configurado em `TOPIC` no script.
2. Publique uma mensagem nesse tópico (ex: `banana` ou `maca`).
3. O script fica conectado em stream ao tópico e, ao receber a mensagem, dispara a ação correspondente definida no dicionário `ACOES`.

## Ações configuradas

| Mensagem | Ação |
|----------|------|
| `banana` | Executa `programa_x.py` |
| `maca`   | Abre a planilha definida em `CAMINHO_PLANILHA` |

## Requisitos

Nos requerimentos, adicionei algumas bibliotecas extras caso
queira evoluir o código. 

Explicação das bibliotecas extras:

Pandas: Acessa e configura documento (incluindo .xsl e .csv)
Pyautogui: Automação de tarefas em python no computador.

```bash
pip install requerimentos.txt
```

## Uso

1. Ajuste a constante `TOPIC` para um nome único e secreto (evite nomes óbvios, pois tópicos no ntfy.sh público não têm senha por padrão).
2. Ajuste `CAMINHO_PLANILHA` para o caminho da sua planilha.
3. Rode o script:

```bash
python ntfy_listener.py
```

4. Envie a mensagem pelo app ntfy no celular para o mesmo tópico.

## Segurança

O servidor público `ntfy.sh` não exige autenticação por padrão — qualquer pessoa que souber o nome do tópico pode publicar nele. Para reduzir o risco:

- Use um nome de tópico longo e aleatório.
- Ou hospede seu próprio servidor ntfy com autenticação.
- Ou valide um token secreto dentro da mensagem antes de executar qualquer ação.
