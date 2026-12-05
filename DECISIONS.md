# Registro de decisões

## 2026-12-04 — Jogo simples, perto da referência

- **Decisão:** regras tão simples quanto o jogo de referência; o terror fica no visual e nas provas.
- **Motivo:** quem joga quer passar o tempo e evoluir, sem nada complexo (pedido do Rodrigo).
- **Impacto:** saiu o Burnout; só 4 mecânicas extras, entrando nas fases 15, 40, 80 e 130.
- **Revisitar:** se os testes pedirem mais variedade.

## 2026-12-04 — Monetização sem interrupção

- **Decisão:** sem intersticial, sem banner, sem energia. Compra única, cosméticos e vídeo opcional.
- **Motivo:** aprovado pelo Rodrigo; jogo de horror com história vende por confiança.
- **Impacto:** M5 usa só vídeo premiado opcional e compra única.
- **Revisitar:** se os números pedirem, um intersticial raro depois da fase 30.

## 2026-12-04 — Godot 4.7 e desenho por código

- **Decisão:** mesma engine e mesma linguagem visual dos outros jogos do estúdio.
- **Impacto:** reaproveita post.gdshader, partículas e o fluxo de build no GitHub Actions.

## 2026-12-04 — Dificuldade medida por robô

- **Decisão:** cada fase é gerada até a vitória de um jogador aleatório ficar perto de um alvo,
  e o jogador atento precisa vencer em pelo menos 90% das partidas.
- **Impacto:** a curva é controlada por número (`gerar.alvo` em cada fase).

## 2026-12-05 — Loops de áudio com folga

- **Decisão:** todo AudioStreamWAV em loop tem loop_end antes do último quadro e 64 quadros de folga copiados do começo.
- **Motivo:** no Infinix X6852 (Android 15, MediaTek), loop_end igual ao tamanho do áudio derrubava o app (SIGSEGV na thread AudioTrack). Confirmado com logcat e testes no aparelho.
- **Impacto:** vale para qualquer jogo do estúdio que sintetiza áudio em loop.
- **Revisitar:** não.
