# AI Lab — Assistente de documentos

Protótipo de processamento de linguagem natural baseado em frequência de termos e resumo extrativo, desenvolvido com apoio de IA para estudo e portfólio. Inclui laboratório de engenharia de prompt, sem execução de modelos generativos ou envio a APIs.

## Recursos
- Leitura de TXT UTF-8 e PDF com camada textual (até 10 MB).
- Indicadores de texto, palavras-chave e resumo extrativo.
- Exportação de relatório e geração de prompts estruturados.

## Executar
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
No Windows, ative com `.venv\Scripts\activate`.

## Testes
```bash
python -m unittest discover -s tests -v
```

## Limitações
Não inclui OCR, autenticação, integração com LLM ou validação semântica. Resumos selecionam frases originais por frequência de termos e podem omitir contexto. Em hospedagem remota, o arquivo é processado no servidor: use somente documentos fictícios ou autorizados. Não publique dados pessoais nem credenciais. O prompt exportado contém o texto do documento; revise antes de enviar a qualquer serviço externo.

## Evolução planejada
Integração opcional com LLM via backend seguro, avaliação de respostas e citações de origem. Nenhuma dessas funcionalidades está implementada nesta versão.
