# Como traduzir o OverFlow · How to translate OverFlow

**Português.** Obrigado por querer levar o OverFlow para o seu idioma!

1. Baixe o arquivo [`modelo.csv`](modelo.csv) e abra numa planilha (Google Planilhas, Excel, LibreOffice).
2. Preencha só a coluna **traducao**. As colunas `portugues` e `english` são a referência.
3. Nas três primeiras linhas, preencha:
   - `@codigo`: o código do idioma em duas letras (por exemplo `fr`, `de`, `it`, `ja`);
   - `@nome`: o nome do idioma escrito nele mesmo (por exemplo `Français`, `Deutsch`);
   - `@prova`: a palavra para "Prova", que abre a legenda de cada fase (por exemplo `Pièce`).
4. Mantenha exatamente os marcadores `%d` e `%s` (são números e nomes que o jogo insere) e as quebras `\n`.
5. Salve como CSV (UTF-8) e envie por uma *issue* no GitHub ou pela página do itch.io.

Para testar antes de enviar: converta com `python3 tools/idiomas.py seu_arquivo.csv` e copie o `.json`
gerado para a pasta `idiomas` de dados do jogo (`user://idiomas/`). O idioma aparece na lista de idiomas.

---

**English.** Thank you for bringing OverFlow to your language!

1. Download [`modelo.csv`](modelo.csv) and open it in a spreadsheet (Google Sheets, Excel, LibreOffice).
2. Fill in only the **traducao** column. The `portugues` and `english` columns are the reference.
3. In the first three rows, fill in:
   - `@codigo`: the two-letter language code (for example `fr`, `de`, `it`, `ja`);
   - `@nome`: the language name written in that language (for example `Français`, `Deutsch`);
   - `@prova`: the word for "Exhibit", which opens each level's caption (for example `Pièce`).
4. Keep the `%d` and `%s` markers exactly as they are (numbers and names inserted by the game) and the `\n` line breaks.
5. Save as CSV (UTF-8) and send it through a GitHub *issue* or the itch.io page.

To test before sending: convert it with `python3 tools/idiomas.py your_file.csv` and copy the generated `.json`
into the game's `idiomas` data folder (`user://idiomas/`). The language shows up in the language list.
