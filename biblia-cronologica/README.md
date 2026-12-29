# Bíblia cronológica com os livros excluídos

- `ordem.txt`: ordem cronológico-didática de todos os livros.
- `traducoes/`: um arquivo por livro traduzido, uma linha por versículo (`capítulo:versículo texto`). `0` é título.
- `montar.py` gera o HTML; `gerar-pdf.js ENTRADA.html SAIDA.pdf` gera o PDF.

Critério de tradução: preferir o sentido e o contexto à literalidade.
Textos-fonte: `scrollmapper/bible_databases` (PorBLivre, CC BY 3.0 BR) e `scrollmapper/bible_databases_deuterocanonical`.
