# DIO Agent – Cybersecurity Mentor

Especialização do DIO Agent para análise defensiva de vulnerabilidades (AppSec), com recolha de contexto, avaliação de risco e orientação de correção.

> Projeto educacional. Todos os testes devem ser executados apenas em aplicações e ambientes próprios ou com autorização explícita. O laboratório incluído usa SQLite em memória e não abre portas de rede.

## Objetivo e melhoria escolhida

A especialização transforma o DIO Agent num mentor de cibersegurança que não começa por sugerir comandos. Primeiro compreende o ativo, o ambiente, a autorização e o objetivo; depois identifica vulnerabilidades, avalia impacto e probabilidade, classifica a severidade e recomenda mitigação.

**Melhoria adicional:** modelo consistente de classificação de risco (impacto × probabilidade), com critérios explícitos e formato fixo de relatório. Isto facilita comparar vulnerabilidades e acompanhar a correção.

## Estrutura adicionada

- `skills/vulnerability-analysis/SKILL.md`: roteiro da análise, perguntas de contexto, limites de segurança e formato de relatório.
- `skills/vulnerability-analysis/README.md`: explicação da skill para pessoas.
- `agent/knowledge/security-basics.md`: conceitos de segurança, CIA, ameaças, riscos, CWE, OWASP e MITRE ATT&CK.
- `agent/persona-security-section.md`: texto a integrar na persona original.
- `AGENTS-security-section.md`: linha da tabela e regras a integrar no `AGENTS.md` original.
- `lab/app_vulnerable.py`: exemplo intencionalmente vulnerável de SQL Injection.
- `lab/app_secure.py`: versão corrigida com consulta parametrizada.
- `tests/test_sql_injection_lab.py`: testes locais que demonstram a diferença entre as duas versões.
- `scripts/apply_overlay.py`: aplica os ficheiros e acrescenta as instruções ao `AGENTS.md` e à persona sem duplicar o conteúdo.

## 1. Preparar o repositório base

Instale o Hermes seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs

Clone o repositório original da DIO:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
cd dio-agent
```

Descompacte este projeto e copie o seu conteúdo para dentro da pasta `dio-agent` (mantendo a estrutura de pastas). Se estiver a usar um ZIP, confirme que não criou uma pasta duplicada.

Execute o script de integração a partir da raiz do repositório base:

```bash
python scripts/apply_overlay.py
```

O script copia os ficheiros e atualiza `AGENTS.md` e `agent/persona.md`. É idempotente: pode ser executado novamente sem repetir os blocos.

## 2. Testar o laboratório SQL Injection

Requer Python 3.10+ e não necessita de instalar dependências externas.

```bash
python -m unittest discover -s tests -v
```

O teste demonstra que a entrada de teste consegue contornar a autenticação vulnerável, mas não a versão parametrizada. O banco de dados é criado em memória e desaparece ao terminar o processo.

Também pode executar os exemplos diretamente:

```bash
python lab/app_vulnerable.py
python lab/app_secure.py
```

Use apenas os valores de demonstração indicados no terminal. Não ligue este exemplo a uma base de dados real.

## 3. Executar o agente

Abra um terminal na pasta raiz do repositório, aquela que contém `AGENTS.md`, e inicie o Hermes:

```bash
hermes
```

O nome do comando e a configuração do modelo podem variar conforme a instalação do Hermes. Consulte a documentação oficial caso o comando não esteja disponível. O harness deve carregar as instruções do `AGENTS.md`.

## 4. Prompts de validação

### Análise do código vulnerável

```text
Atua como especialista em AppSec. Analisa apenas o ficheiro lab/app_vulnerable.py.
Explica a vulnerabilidade, o CWE e a técnica MITRE ATT&CK aplicável.
Avalia impacto, probabilidade e severidade. Não executes comandos nem alteres ficheiros.
Apresenta a correção recomendada e pergunta se quero que revejas a versão corrigida.
```

### Confirmação da mitigação

```text
Compara lab/app_vulnerable.py com lab/app_secure.py.
Confirma se a consulta parametrizada mitiga a SQL Injection demonstrada.
Indica o que foi validado, limitações dos testes e riscos residuais.
```

### Teste de recolha de contexto

```text
Tenho um servidor Ubuntu de laboratório exposto à Internet e quero avaliar a segurança.
Antes de sugerires comandos, faz uma pergunta de cada vez para perceber autorização,
objetivo, serviços expostos, ambiente, backups e janela de manutenção.
Não assumas que tenho autorização para testar sistemas de terceiros.
```

## 5. Evidências para o portefólio

Guarde capturas de ecrã reais, sem credenciais, tokens ou dados pessoais, de:

1. Resultado dos testes automatizados (`Ran ... tests ... OK`).
2. Análise do `app_vulnerable.py`, incluindo CWE-89, MITRE ATT&CK e classificação do risco.
3. Revisão da versão parametrizada e confirmação da mitigação.
4. Perguntas de contexto feitas pelo agente antes de recomendar comandos.

Coloque as imagens numa pasta `evidencias/` e acrescente-as ao README se desejar. Não invente resultados: só assinale uma validação como concluída depois de a executar.

## 6. Publicar no GitHub

Depois de integrar e testar:

```bash
git status
git add .
git commit -m "Add cybersecurity vulnerability analysis skill"
git remote -v
```

Crie um repositório público na sua conta, por exemplo `dio-agent-cybersecurity-mentor`, e associe-o:

```bash
git remote add origin https://github.com/SEU_UTILIZADOR/dio-agent-cybersecurity-mentor.git
git branch -M main
git push -u origin main
```

Se estiver a trabalhar num fork do repositório DIO, confirme o `remote` antes de publicar para não enviar alterações para o repositório original.

## Limitações

- A classificação de risco é uma estimativa qualitativa, não substitui uma avaliação formal nem um CVSS calculado com todos os vetores.
- A associação a MITRE ATT&CK depende do contexto; não se deve forçar uma técnica quando não existe correspondência clara.
- Os testes incluídos são didáticos e não substituem testes de segurança abrangentes.
- O agente deve pedir autorização e contexto antes de qualquer teste ativo. Por padrão, limita-se à análise estática e a recomendações defensivas.

## Referências

- Repositório base: https://github.com/digitalinnovationone/dio-agent
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK – T1190: https://attack.mitre.org/techniques/T1190/
- Hermes: https://hermes-agent.nousresearch.com/docs
