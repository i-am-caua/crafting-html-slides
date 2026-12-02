# crafting-html-slides

Skill para criação, redesign e auditoria de apresentações HTML standalone (*editorial-grade*) pensadas para projetores de sala de aula e conferências.

## O que esta skill resolve

- **Temas claros com liberdade criativa:** ensina a derivar paletas próprias a partir do tema da apresentação (com 8 pontos de partida de domínios diferentes), exigindo contraste WCAG verificado para projetor.
- **Tipografia grande e escaneável:** corpo `>= 20px` em `1280×720`, contraste alto, pareamentos tipográficos adequados ao assunto e tópicos enxutos (sem paredões de texto).
- **Zero *AI slop*:** elimina cartões flutuantes arredondados, gradientes roxos genéricos, caixas dentro de caixas, pílulas excessivas e `transition: all`.
- **Animações refinadas (Emil Kowalski / Apple motion):** inclui 3 motores WAAPI de transição entre slides (`Blur-Bridged Glide`, `Curtain Wipe` com `clip-path` e `Apple Depth Push`), simultâneos, interruptíveis na hora (teclado e clique) e respeitando `prefers-reduced-motion`.
- **Auditoria automatizada:** acompanha script Python zero-dependências para checar contraste, tamanho de fonte projetado, densidade textual, sintaxe e sinais de *AI slop*.

## Estrutura

```text
crafting-html-slides/
├── SKILL.md                              # Instruções principais e workflow da skill
├── references/
│   ├── anti-slop-catalog.md              # Catálogo de anti-padrões e substituições editoriais
│   ├── palettes-and-typography.md        # Fórmula de paletas, 8 sementes de domínio e tipografia
│   └── layouts-and-motion.md             # Arquétipos de layout e motores de transição entre slides
└── scripts/
    └── audit_slides.py                   # Auditor automático de HTML (contraste, fontes, densidade, slop)
```

## Instalação rápida

Clone diretamente na pasta global de skills do seu agente (exemplo Antigravity):

```bash
git clone https://github.com/i-am-caua/crafting-html-slides.git ~/.gemini/config/skills/crafting-html-slides
```

## Auditoria de um deck HTML

```bash
python3 scripts/audit_slides.py caminho/para/seus_slides.html
```
