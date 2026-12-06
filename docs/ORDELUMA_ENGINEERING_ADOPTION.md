# Adoção do Ordeluma Engineering Standard — OES v1

**Status: PLANEJADO / AUDITORIA PENDENTE.** Este documento não declara testes executados nem conformidade.

## Contexto observado
Automação de redes em fase inicial.

## Controles prioritários para este projeto
Revisar escopos e permissões de integrações, aprovação humana antes de postar, tokens, logs e segregação dos ambientes.

## Restrição de segurança e publicação
NÃO conectar contas nem publicar sem autorização específica.

## Gates de entrega
1. Feature → develop: revisão, testes, lint, varredura de segredos/dependências, contratos.
2. Develop → QA: regressão, fluxos críticos, validação de regras de negócio.
3. QA → pre-prod: testes E2E, acessibilidade, concorrência/performance conforme risco, segurança.
4. Pre-prod → main: evidências, rollback e aprovação do responsável, quando exigida.
5. Após main: smoke, logs/alertas e reversão se necessário.

## Evidências exigidas
Registrar commit SHA, links de CI, testes manuais, defeitos conhecidos, decisão de release e plano de rollback. **CI verde isoladamente não prova funcionamento real.**

## Próxima auditoria
Inventariar stack, branches, workflows, secrets, integrações, hospedagem, backups e fluxos críticos. Classificar cada controle como IMPLEMENTADO, TESTADO, PENDENTE ou NÃO APLICÁVEL. Nenhum deploy ou alteração funcional foi realizado nesta adoção inicial.

Padrão central: Ordeluma Engineering Standard (OES v1) — *Não basta funcionar, tem que funcionar bem.*
