# Portões de qualidade

Nenhum marco avança só porque compilou.

1. Implementar uma mudança pequena e verificável.
2. `godot --headless --path . --quit-after 300` sem `ERROR` nem `SCRIPT ERROR`.
3. `godot --headless --path . -s tests/rodar.gd` passando.
4. Mudou arte, layout ou interface: rodar `tools/captura.tscn` e olhar as capturas.
5. Mudou fase: rodar `tools/gerar_fases.gd` e conferir a vitória do robô atento (≥ 90%).
6. Atualizar TASKS, DECISIONS e CHANGELOG.
7. Distribuição móvel só depois de testar em aparelho real.
