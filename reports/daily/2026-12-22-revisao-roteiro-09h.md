item: publishing/drafts/2026-12-23-youtube-historia-quem-liga-mais-09h.md + workspace/scripts/historia-quem-liga-mais.json (versão A); knowledge/copy/PLAYBOOK.md (só CLAUDE.md e fontes)
parecer: AJUSTES NECESSÁRIOS
bloqueantes: nenhum

ajustes:
Roteiro A (os de fala vêm antes de gerar as vozes, para não gastar créditos duas vezes)
1. Cenas 5 e 7: a lição é a ordem, mas a loja não é posicionada nela. O guia (Passo 3) põe "lojas" no nível 3 e "cartão de crédito" no nível 2; com "cartão da loja ... oito meses atrasado" seguido de "Depois, o que cresce rápido", dá para entender que a loja vem em segundo. Dizer onde ela entra (ou que depende dos encargos).
2. "Paga primeiro" (título, cena 10, descrição): o guia trata a ordem como prioridade de negociação das dívidas em atraso ("negocie primeiro"). Alinhar a formulação ou confirmar que a extensão para pagamento é intencional.
3. Cena 6: "vê quanto sobra. Parcela só sai desse pedaço" omite a margem para imprevistos que o guia desconta (Passo 2) e que a tela da cena 5 mostra.
4. Extensão: cerca de 152 palavras (narração, pensamento e esposa), acima das 120-140 do roteirista. Estimativa de 70 s ou mais a 1.1x. Encurtar antes de gerar as vozes (cenas 7, 9 ou 10) ou aceitar, como no D-029.
5. Legenda TikTok: falta "Não promete desconto, prazo nem acordo aprovado", que está na descrição do YouTube.
6. Passagem para publicação: registrar que no TikTok se deve ligar a divulgação de conteúdo comercial, opção "Sua marca" (kit próprio). A descrição do YouTube também pode dizer que o kit é da Vitrin3 Inteligente.
7. Passagem para renderização: rodar --preview antes de gerar as vozes (o roteirista exige; a ficha não lista).

Versão B (proposta, não será renderizada)
8. "A luz não liga antes" é afirmação sem fonte e pode sugerir corte sem aviso. Reescrever.

PLAYBOOK
9. §6: o exemplo "A linha que falta em quase toda conta de cabeça" é generalização sem fonte, oferecida como bullet pronto. A ressalva abaixo dele não impede o uso; tirar "quase toda".
10. Fonte ÁUDIO (§8): não há transcrição salva na pasta, então não foi possível conferir. Salvar a transcrição local.

conferido e sem problema:
- Sem promessa de resultado, urgência falsa, prova social, dado inventado ou marca de terceiro. Encargos aparecem como "pode juntar".
- Rodapé "História fictícia · material educativo" no JSON; aviso na descrição e na legenda.
- Links iguais aos de links.csv (Kiwify para YouTube, Eduzz para TikTok). Sem preço, conforme a grade das 09h.
- Título com 47 caracteres; 5 hashtags.
- Textos fixos das cenas coerentes com a narração (cartao, olhos, chamadas, mesa-planilha, manha, app). Todas as cenas existem; chaves de voz aceitas; efeitos existentes e tonais; sem campo "ambiente" (D-029).
- Itens do kit2 (ordem de prioridade, modelos, planilha simuladora) existem no guia e na página de vendas.
- Versão A e ficha batem (falas, selos, efeitos, 12 falas: Mário 11, Luciana Cadar 1).
- Escopo: entregas em publishing/drafts/ e workspace/scripts/; status draft, agendar: nao.
- PLAYBOOK não contradiz o CLAUDE.md: escassez, depoimento, promessa e conteúdo oculto estão em "Não usar".

não verificado:
- Render, áudio e duração real (nada foi executado).
- PDFs de knowledge/copy (atribuição item a item e eventual cópia de frases) e o .ogg.
- Fontes externas do guia (conferidas só contra o próprio guia).

fontes verificadas:
- workspace/products/kit-negociacao-dividas/guia.md (Passos 1 a 3, modelos)
- workspace/sales-pages/kit-negociacao-dividas/pagina-vendas.md
- data/affiliate-offers/links.csv
- scripts/render_historia.py (efeitos), render_historia2.py, render_historia3.py
- https://support.google.com/youtube/answer/1311392 (acesso 2026-12-22): confirma o PLAYBOOK §8
- https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/promoting-a-brand-product-or-service?lang=en (acesso 2026-12-22, lida pelo resumo da busca): divulgação exigida ao promover negócio próprio
