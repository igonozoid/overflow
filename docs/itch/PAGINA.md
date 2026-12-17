# Página do itch.io — OverFlow

Endereço: <https://igonoz.itch.io/overflow> · Edite em **Dashboard → OverFlow → Edit game**.

## Campos principais

| Campo | Valor |
|---|---|
| **Title** | OverFlow: Vellum Corp |
| **Project URL** | `overflow` |
| **Short description / tagline** | Puzzle de cores e fila, de uma mão só, num escritório que não deveria existir. 1.500 fases. |
| **Classification** | Games |
| **Kind of project** | Downloadable (Android, Windows, Linux e macOS) |
| **Release status** | In development |
| **Pricing** | No payments (grátis) |
| **Genre** | Puzzle |
| **Tags** | `puzzle`, `casual`, `horror`, `pixel-art`, `mobile`, `one-hand`, `relaxing`, `godot`, `2d`, `singleplayer` |
| **AI generation disclosure** | Sim: código, arte desenhada por código e textos foram criados com ajuda de IA (Claude). |
| **Languages** | Portuguese (Brazil), English, Spanish |
| **Inputs** | Touchscreen, Mouse |
| **Cover image** | `imagens/capa_630x500.png` |
| **Screenshots** | `imagens/gif_jogo.gif` primeiro, depois `imagens/tela_1_menu.png` a `tela_7_natal_prova.png` (720 × 1280, em retrato) |
| **Visibility** | Public |

### Tema (Edit theme, na barra do topo da página)

| Opção | Valor |
|---|---|
| Banner (Header image) | `imagens/banner_960x300.png` |
| Background image | `imagens/fundo_512.png` (repetir) |
| BG color | `#080b11` |
| BG2 color (fundo do conteúdo) | `#10151f` |
| Text color | `#e9e6df` |
| Link color | `#8fd9c2` |
| Button color | `#2f8f6f` |
| Fonte do título / do texto | Space Mono (a mais próxima da fonte do jogo) / Lato |
| Layout | conteúdo à esquerda, capturas na coluna da direita |

### Descrição formatada

Em **Edit game → Description**, troque para o modo HTML e cole `descricao.html`.
O repositório é público, então as imagens já vêm direto do GitHub e não precisam ser enviadas.

### GitHub (prévia ao compartilhar o link)

Em **github.com/igonozoid/overflow → Settings → General → Social preview → Edit → Upload an image**,
envie `imagens/github_social_1280x640.png`.

### Ícone e logo

- `imagens/icone_1024.png`: ícone do jogo e avatar.
- `imagens/emblema_512.png` e `imagens/logo.png` (fundo transparente): para posts e devlogs.

### Arquivos para download

`tools/publicar_itch.sh <versão>` envia os canais `android`, `windows`, `linux`, `mac` e
`modelo-de-traducao` (o modelo de tradução, `docs/traducao/modelo.csv`). Nomes em **Uploads**: "OverFlow — Android (APK)",
"OverFlow — Windows (64 bits)", "OverFlow — Linux (64 bits)", "OverFlow — macOS (Intel e Apple Silicon)" e "Modelo de tradução (CSV)".

---

## Descrição em texto puro (se preferir não usar o HTML)

### Português

**Bem-vindo à Vellum Corp.** Você é o novo supervisor de turno. Ninguém lembra o que a empresa
produz. O expediente começa no 40º andar e não termina no térreo: abaixo dele há 20 andares de subsolo.

Cada fase é um arquivo guardado em pixels. Sua equipe desmonta o arquivo bloco a bloco, e cada um
que você conclui vira uma **prova** do que a empresa esconde.

- **Toque no cubículo da frente** de uma coluna: ele vai para uma vaga da esteira.
- Os funcionários levam só os blocos **da cor do departamento** que estão expostos.
- Quatro vagas cheias e ninguém trabalhando: **OVERFLOW**. Segure o dedo para acelerar.
- **1.500 fases**, 25 por andar, do 40º andar ao 20º subsolo, com dificuldade que sobe devagar. Todas têm solução.
- Almoxarifado com vantagens, Vestiário com uniformes e o tema **Natal na Vellum**.
- **Sem anúncio forçado**: vídeos são opcionais e dão clipes. No computador, nenhum anúncio.
- Português, inglês e espanhol. Tudo desenhado e sintetizado por código.

### English

**Welcome to Vellum Corp.** You are the new shift supervisor. Nobody remembers what the company
makes. The shift starts on the 40th floor and does not end at the lobby: below it lie 20 basement floors.

- **Tap the front cubicle** of a column to send its team to the conveyor.
- Workers only take exposed blocks of their department's color.
- Four slots full and nobody working: **OVERFLOW**. Hold your finger to speed up.
- **1,500 levels**, 25 per floor, from the 40th floor down to the 20th basement, with a gentle difficulty curve. Every level is solvable.
- Supply room power-ups, a wardrobe and the **Christmas at Vellum** theme.
- **No forced ads**: videos are optional and give paper clips. No ads at all on desktop.
- Portuguese, English and Spanish. Everything drawn and synthesized in code.

### Rodapé

Desenvolvido por **IGNF LAB** · CNPJ 46.896.045/0001-97 · Teutônia, RS, Brasil
Suporte e contato: <https://ignf.com.br/contato/>

---

## Como refazer as imagens

```bash
godot --path . res://tools/divulgacao.tscn
python3 docs/itch/gerar_arte.py
```

O primeiro comando joga sozinho dentro de uma tela virtual de 1080 × 1920 e grava os quadros em
`docs/itch/imagens/quadros/` (fora do Git). O segundo monta capa, banner, telas, emblema, fundo e GIF.
