# Editor de pixels (módulo reutilizável)

Grade de pintura de pixel art para Godot 4, sem dependência de nenhum jogo. Feita para o OverFlow
e pensada para ser copiada para outros projetos: copie a pasta `addons/editor_pixel/` e use a classe
`GradePixel` (um `Control`).

- Paleta de cores livre (`paleta`), ferramentas pincel, borracha, balde e conta-gotas, desfazer, espelhar,
  redimensionar, toque e mouse.
- Exporta como linhas de letras (`para_linhas`) e como imagem (`para_imagem`), e importa de linhas (`de_linhas`).
- O desenho de cada célula pode ser trocado por uma função (`desenha_celula`), para seguir o visual do jogo.

O que é específico de cada jogo (dificuldade, testar, jogar a fase) fica fora do módulo: no OverFlow, em `ui/editor.gd`.
