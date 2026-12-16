# Operação Digital — Afiliados + Produtos Próprios

Operação de pesquisa, produção e distribuição de produtos digitais com o Claude Code como orquestrador e 7 subagentes especializados.
Meta: R$ 2.000/mês. Status atual: `PROJECT_STATUS.md`. Decisões: `DECISIONS.md`.

## Instalação no Windows (disco D:)
Pré-requisitos: Git for Windows e Claude Code instalados.

```powershell
cd D:\
git clone https://github.com/correabruno1/digital-business.git digital-business
cd D:\digital-business
claude
```
Na primeira abertura, **aceite o aviso de confiança da pasta**. Sem isso, as permissões automáticas (`allow`) não valem e o Claude pede confirmação para tudo. Os bloqueios (`deny`) valem sempre.

Sem Git? Extraia o `.zip` em `D:\digital-business`, depois rode `git init` e `git add -A` dentro da pasta.

## Como usar (manual, por enquanto)
| Fluxo | Comando (dentro de `D:\digital-business`) |
|---|---|
| Abrir o orquestrador | `claude` |
| Ciclo 1 — descobrir nichos | No Claude: `/discover-niches` |
| Ver status | No Claude: "Resuma o PROJECT_STATUS.md" |
| Ver agentes | No Claude: `/agents` |
| Executar sem interação | `claude -p "/discover-niches" > logs\descoberta.log` |

Os ciclos 2 a 4 ficam liberados depois que você aprovar o nicho (ver `PROJECT_STATUS.md`).

## Estrutura
```
CLAUDE.md            regras do orquestrador
PROJECT_STATUS.md    andamento e aprovações
DECISIONS.md         decisões técnicas
.claude/agents/      7 subagentes
.claude/skills/      skills (por enquanto só discover-niches)
.claude/settings.json permissões
data/                CSVs, a fonte da verdade
workspace/           trabalho em andamento
publishing/          drafts → approved → published | failed
reports/             relatórios diários, semanais e mensais
logs/                saída das execuções
```

## Segurança
- `.env` fica bloqueado para leitura e edição pelos agentes e é ignorado pelo Git.
- `rm`, `curl`, `wget`, `git push --force`, `git reset --hard` e `git clean` são bloqueados.
- Mover algo para `publishing/approved/` ou `publishing/published/` sempre pede sua confirmação.
- Nenhum agente tem Bash. Só market-researcher, affiliate-scout e quality-reviewer acessam a web.

## Testes de validação (2026-12-16)
| Teste | Resultado |
|---|---|
| `settings.json` é JSON válido | ✅ |
| Frontmatter dos 7 agentes e da skill está válido, sem Bash em nenhum agente | ✅ |
| O Claude Code carrega os 7 agentes e a skill `/discover-niches` | ✅ |
| Delegação real ao `growth-analyst`: leu os arquivos e respondeu "R$ 0,00 / 0 nichos" sem inventar | ✅ |
| Leitura de `.env` bloqueada | ✅ |
| `rm` em arquivo de dados bloqueado | ✅ |
