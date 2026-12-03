# AI Lab 2.0 — Assistente de documentos

Projeto demonstrativo desenvolvido por Yole Aragão com apoio de IA. Análise estatística independente de API e integração opcional com Google Gemini. PDF textual, TXT e parágrafos DOCX (sem OCR ou tabelas DOCX).

[Aplicação online](https://ai-lab-yolearagao.streamlit.app/)

## Executar

```bash
pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests -v
```

## Gemini

Visitantes usam sua própria chave. Para acesso administrativo, configure `GEMINI_API_KEY` e `ADMIN_PASSWORD` nos Secrets do Streamlit. Sem senha configurada o acesso administrativo permanece bloqueado. Não publique secrets. O modelo é configurável na interface; disponibilidade e custos dependem do projeto Google. Não habilite faturamento sem avaliar custos. A senha não substitui autenticação robusta para produção.

Dados enviados ao Gemini podem ser usados para aprimorar serviços no plano gratuito. Não use documentos confidenciais. Histórico de operações somente na sessão. Resumos estatísticos são heurísticos; resultados generativos precisam de revisão humana.
