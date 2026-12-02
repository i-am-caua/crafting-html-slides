# crafting-html-slides

Skill autocontida para criação, redesign e revisão de apresentações HTML standalone **nível Awwwards**, incorporando integralmente a filosofia de *Design Engineering* do **Emil Kowalski** com **liberdade criativa total** sob uma única restrição estética: **paletas 100% claras**.

## O que esta skill entrega

- **Liberdade total de direção de arte (zero molde único):** cada apresentação nasce de um *Art Direction Brief* próprio — podendo explorar editorial fotográfico, color-blocking Bauhaus/suíço, glass tátil diurno, tipografia cinética, Bento refinado, monografia arquitetural ou laboratórios interativos em Canvas/SVG/WebGL, com navegação (*chrome*) desenhada sob medida.
- **Paletas 100% claras sem convergência para bege/off-white:** liberdade cromática completa em superfícies luminosas (branco galeria, sálvia suave, manteiga, céu glacial, lilás pálido, areia, gradientes diurnos sutis e tintas cromáticas profundas) com contraste WCAG matematicamente verificado — banindo apenas clichês reais de *AI slop* (gradientes neon roxo-rosa genéricos de SaaS, card-soup repetitivo e texto lavado).
- **Emil Kowalski Design Engineering 100% incorporado (autocontido):** inclui integralmente filosofia de *taste*, detalhes invisíveis compostos, framework de decisão de animação, curvas fortes (`--ease-out`, `--ease-in-out`, `--ease-drawer`), springs, `clip-path` (tabs duplicados, reveals, comparison sliders), *blur bridging*, `@starting-style`, gestos/swipe com momentum (`velocity > 0.11`) e *pointer capture*, regras de performance GPU, acessibilidade (`prefers-reduced-motion`, `@media (hover: hover) and (pointer: fine)`), princípios do Sonner, staggers curtos não-uniformes e formato obrigatório de review em tabela `| Before | After | Why |`.
- **Ergonomia invisível + momentos interativos nativos da web:** tela cheia `100vw × 100dvh` sem scroll vertical, atalhos de teclado (`←`/`→`/`Espaço`/`Home`/`End`/`O`/`Esc`), swipe tátil com momentum, overview em `<dialog>`, sincronização de hash na URL e 1 a 3 momentos interativos sob medida que elevam a narrativa.
- **Auditor técnico objetivo (`scripts/audit_slides.py`):** script Python zero-dependências que valida apenas guardrails objetivos (tema claro, contraste WCAG real, higiene técnica completa do Emil e sintaxe JS/JSON) sem punir escolhas criativas válidas.

## Estrutura

```text
crafting-html-slides/
├── SKILL.md                                 # Guia operacional principal (autocontido)
├── references/
│   ├── art-direction-and-light-color.md     # Direção de arte livre, paletas claras diversas e tipografia Awwwards
│   ├── emil-design-engineering.md           # Referência completa do Design Engineering de Emil Kowalski
│   └── presentation-craft-and-slop.md       # Ergonomia, coreografia de slides, interatividade e anti-slop cirúrgico
└── scripts/
    ├── audit_slides.py                      # Guardião técnico automático (contraste, tema claro, Emil, sintaxe)
    └── test_audit_slides.py                 # Testes unitários do auditor
```

## Instalação rápida

Clone diretamente na pasta global de skills do seu agente (exemplo Antigravity):

```bash
git clone https://github.com/i-am-caua/crafting-html-slides.git ~/.gemini/config/skills/crafting-html-slides
```

## Auditoria e testes

```bash
# Auditar um deck HTML
python3 scripts/audit_slides.py caminho/para/seus_slides.html

# Rodar os testes unitários do auditor
python3 -m unittest scripts/test_audit_slides.py -v
```
