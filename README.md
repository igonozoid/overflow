# OVERFLOW

**Puzzle de cores e fila, de uma mão só, num escritório que não deveria existir.**

Você é o supervisor de turno da Vellum Corp. Despache as equipes dos cubículos para
desmontar cada arquivo em pixels, bloco a bloco, antes que a esteira de pendências
transborde. Cada arquivo concluído vira uma prova do que a empresa esconde.

![Godot 4.7](https://img.shields.io/badge/Godot-4.7-478cbf?logo=godotengine&logoColor=white)
![Android](https://img.shields.io/badge/Android%20·%20Linux-grey)

## Como jogar

1. Toque no cubículo da frente de uma coluna. Ele vai para uma vaga da esteira.
2. Os funcionários saem e levam os blocos alcançáveis da cor do departamento.
3. Um bloco é alcançável quando encosta na borda ou num vazio aberto para fora.
4. Cubículo sem trabalho fica parado na vaga. Esteira cheia e ninguém trabalhando: **OVERFLOW**.
5. Segure o dedo na tela para acelerar.

## Rodar

```bash
godot --path .
```

## Ferramentas

| Comando | O que faz |
| --- | --- |
| `godot --headless --path . -s tests/rodar.gd` | Testes das regras e de todas as fases |
| `python3 tools/desenhos/fases_andar_40_39.py` | Desenha as imagens das fases 11 a 50 e grava os arquivos das fases |
| `godot --headless --path . -s tools/gerar_fases.gd` | Gera os cubículos das fases e mede a dificuldade com o robô |
| `godot --path . res://tools/captura.tscn -- 7 f7` | Joga a fase 7 sozinho e salva capturas em `tools/capturas/` |
| `godot --path . res://tools/arte.tscn` | Gera o ícone (512, 192 e 1024) e o logo a partir do emblema |
| `godot --headless --path . res://tools/ouvir.tscn` | Salva a música e os efeitos em WAV em `tools/capturas/` |
| `tools/apk.sh` (ou `tools/apk.sh instalar`) | Gera o APK aqui no computador e, com o celular no USB, instala nele |

O GitHub Actions gera o APK e o build de Linux só quando acionado à mão (aba Actions > build > Run workflow), para poupar os minutos gratuitos.

## Estrutura

- `core/` regras puras (sem desenho), fases, gerador, robô, configurações
- `game/` a cena da fase
- `gfx/` desenho por código, partículas, fundo e pós-processamento
- `ui/` menu, pausa e telas de fim
- `audio/` sons sintetizados por código
- `levels/` fases em JSON (esquema em `core/fase.gd`)

iPhone: veja [docs/IOS.md](docs/IOS.md).

Documentos: [CANON](CANON.md) · [ART_BIBLE](ART_BIBLE.md) · [SCOPE](SCOPE.md) · [DECISIONS](DECISIONS.md) · [TASKS](TASKS.md) · [QUALITY_GATES](QUALITY_GATES.md) · [CHANGELOG](CHANGELOG.md)

## Desenvolvedor

**IGNF Projetos e Serviços de Engenharia LTDA** · IGNF LAB
CNPJ 46.896.045/0001-97
R. Dom Pedro II, 862, Sala 101-B, Bairro Canabarro, Teutônia/RS, CEP 95.890-000
[contato@ignf.com.br](mailto:contato@ignf.com.br) · WhatsApp [(51) 98101-6345](https://wa.me/5551981016345) · [ignf.com.br](https://ignf.com.br) · [IGNF LAB](https://ignf.com.br/ignf-lab/)
