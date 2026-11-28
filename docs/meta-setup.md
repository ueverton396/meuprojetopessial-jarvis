# Meta e Firebase — integração inicial

1. Criar um aplicativo em https://developers.facebook.com/apps/ e configurar o caso de uso adequado para uma Página do Facebook administrada pelo titular.
2. Autorizar as permissões aplicáveis (por exemplo, pages_show_list, pages_read_engagement e, somente na fase de publicação, pages_manage_posts), observando revisão de aplicativo e modo de desenvolvimento da Meta.
3. Obter o Page ID e Page Access Token via fluxo oficial. Não colar tokens em conversas, código, README, commits ou coleções exportadas.
4. Configurar META_PAGE_ID e META_PAGE_ACCESS_TOKEN no ambiente seguro. Configurar JARVIS_API_KEY para restringir o backend.
5. Executar GET /v1/meta/status e GET /v1/meta/page pelo Swagger ou Postman; validar GET /v1/meta/feed.
6. Em QA, simular publicações sem acessar o endpoint de escrita; ativação real é uma etapa futura aprovada pelo proprietário.

O cliente implementa GET /{page-id} e GET /{page-id}/feed; a chamada POST /feed está preparada, mas não há rota pública para acioná-la nesta versão. A API não foi testada contra credenciais reais.

Firebase: criar projetos separados de teste, homologação e produção. O Firebase Admin SDK e a persistência Firestore serão integrados na próxima etapa, com credenciais gerenciadas e controle de acesso separado. Os rascunhos atuais são temporários (memória); não há agendamento automático.
