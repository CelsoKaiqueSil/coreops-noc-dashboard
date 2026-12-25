# Segurança e dados públicos

Este repositório é uma demonstração com dados fictícios.

- Credenciais ficam em variáveis de ambiente. O arquivo `.env` nunca entra no Git.
- Exemplos e exportações usam apenas os dados fictícios deste repositório.
- `python scripts/check_publication.py` procura segredos e endereços internos antes de cada envio. Ele ajuda, mas não
  substitui a revisão de uma pessoa.
- Se um segredo for publicado, revogue-o primeiro e depois limpe o histórico.
- Os endereços IP usam as faixas reservadas para documentação (RFC 5737).
- A dashboard não se conecta a nenhum sistema. As alterações ficam só no `localStorage` do navegador.

Para relatar uma falha, não anexe credenciais nem dados pessoais. Se o assunto for sensível, use o canal privado de
segurança do GitHub.
