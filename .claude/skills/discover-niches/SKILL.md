---
name: discover-niches
description: Ciclo 1 (Descoberta). Pesquisa pelo menos 10 nichos, pontua com critérios ponderados, registra evidências e fontes e apresenta os 3 melhores para aprovação do usuário. Use quando o usuário pedir para descobrir, comparar ou reavaliar nichos.
---

# Descoberta de nichos

## Quem executa
O orquestrador delega a pesquisa a **um** subagente `market-researcher`. Depois, **um** `quality-reviewer` audita o relatório. Não acione outros agentes nesta skill.

## Passos
1. Leia o briefing mais recente em `workspace/research/*briefing-descoberta*.md` (lista de candidatos e restrições).
2. Delegue ao `market-researcher`: pesquisar **≥10 nichos**, cobrindo para cada um:
   1. Problemas recorrentes e público comprador (com evidências).
   2. Concorrentes e produtos existentes (preços públicos quando visíveis).
   3. Existência de programas/ofertas afiliadas (Hotmart, Kiwify, Eduzz, Monetizze, Amazon BR).
   4. Dificuldade de produzir conteúdo para vídeos curtos e Pinterest.
   5. Possibilidades de produto próprio de baixo custo (guia, planner, templates, checklist).
   6. Riscos (regulatórios, reputacionais, de plataforma).
3. Pontue cada critério de 0 a 10 e calcule a nota ponderada:

| Critério | Peso | Coluna CSV |
|---|---|---|
| Evidência de demanda | 25% | demanda |
| Intenção de compra | 20% | intencao_compra |
| Oferta de produtos afiliados | 15% | oferta_afiliados |
| Facilidade de criar produto próprio | 15% | facilidade_produto |
| Concorrência e diferenciação | 10% | diferenciacao |
| Facilidade de produzir conteúdo | 10% | facilidade_conteudo |
| Baixo risco operacional | 5% | baixo_risco |

`nota_ponderada = 0.25*demanda + 0.20*intencao_compra + 0.15*oferta_afiliados + 0.15*facilidade_produto + 0.10*diferenciacao + 0.10*facilidade_conteudo + 0.05*baixo_risco`

Coluna `confianca`: `alta` (maioria das notas apoiada em evidência), `media`, `baixa` (maioria hipóteses).

4. Registre em `data/market-research/niche-scores.csv` e no relatório `workspace/research/AAAA-MM-DD-nichos.md`.
5. Delegue ao `quality-reviewer` a auditoria do relatório (fontes por amostragem, números sem fonte).
6. Se houver bloqueantes, devolva ao `market-researcher` **uma vez**; depois apresente com as ressalvas.
7. Apresente ao usuário: top 3, nota, confiança, hipótese de monetização e principais lacunas. **Peça a escolha do nicho.**
8. Atualize `PROJECT_STATUS.md`. Registre a escolha do usuário em `DECISIONS.md` quando ela vier.

## Proibido nesta skill
- Criar produto, página de vendas ou conteúdo.
- Inventar volume de busca, vendas, comissões ou demanda. Use `DADO INDISPONÍVEL` / `HIPÓTESE`.
- Cadastrar-se em plataformas.

## Orçamento de uso
Uma execução = 1 market-researcher + 1 quality-reviewer (+ no máximo 1 retrabalho). Se o pesquisador precisar de mais de ~40 buscas, ele deve parar, entregar o parcial e indicar o que falta.
