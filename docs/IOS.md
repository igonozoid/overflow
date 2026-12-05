# Build para iPhone

O projeto já está pronto para iOS: preset "iOS" em `export_presets.cfg`, ícone de 1024 px em
`icons/icone_1024.png`, tela de abertura com a cor de fundo do jogo, margens da área segura
(entalhe e barra de gestos) e vibração que usa o motor háptico do iPhone.

## O que é preciso

- Um Mac com Xcode (pode ser emprestado ou um Mac na nuvem, como MacinCloud ou GitHub Actions `macos-latest`).
- Conta Apple Developer (99 dólares por ano) para instalar em iPhones e publicar.
- Godot 4.7.2 com os templates de exportação instalados no Mac.

## Passo a passo

1. No [Apple Developer](https://developer.apple.com/account), anote o **Team ID** (10 caracteres).
2. Crie o App ID `com.igonoz.overflow` em Certificates, Identifiers & Profiles.
3. No Godot, abra Projeto > Exportar > iOS e preencha **App Store Team ID**. Deixe "Export Project Only" ligado.
4. Exporte. Sai uma pasta com `OverFlow.xcodeproj`.
5. Abra o `.xcodeproj` no Xcode, escolha o time em Signing & Capabilities e rode num iPhone ligado ao Mac.
6. Para testadores: Product > Archive, depois Distribute App > App Store Connect. O build aparece no
   **TestFlight**, e você convida testadores por e-mail.
7. Para a App Store: preencha a página do app no App Store Connect (capturas, descrição, classificação
   etária, privacidade) e envie para revisão.

## Pelo Linux

O Godot no Linux gera o projeto Xcode, mas não o `.ipa`: o empacotamento e a assinatura só
acontecem no Mac. Para testar a exportação aqui, preencha um Team ID qualquer e rode:

```bash
godot --headless --path . --export-release "iOS" build/ios/OverFlow.ipa
```
