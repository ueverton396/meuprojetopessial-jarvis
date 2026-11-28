# Política de ambientes

Esta proposta pode ser aplicada aos três repositórios de forma independente: Facebook Jarvis API, Agenda Claudiene e Vitrine da Penha.

- Teste: mudanças em desenvolvimento, testes automatizados, dados fictícios, nenhuma postagem real.
- Homologação: versão candidata, dados isolados, aprovação funcional; nenhuma postagem real por padrão.
- Produção: versão aprovada, credenciais e dados de produção; deploy com aprovação manual.

Configurações em environments/; segredos no ambiente de execução ou gerenciador de segredos. Cada ambiente tem seu próprio projeto Firebase quando essa tecnologia se aplica. Branches não criam infraestrutura automaticamente. A implantação de cada ambiente precisa de configuração específica e validação.

Nunca promover diretamente uma feature à produção. Nenhum projeto deve compartilhar bancos, credenciais ou tokens com outro.
