# Fundamentos de Cibersegurança

## Conceitos essenciais

- **Ativo:** recurso com valor para uma organização, como dados, aplicações, servidores, contas ou processos.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza técnica, humana ou processual que pode ser explorada.
- **Exploração:** utilização de uma vulnerabilidade para produzir um efeito.
- **Risco:** combinação da probabilidade de um evento e do impacto que teria.
- **Controlo:** medida preventiva, detetiva ou corretiva que reduz risco.

Uma vulnerabilidade não significa automaticamente que ocorreu um ataque. É necessário considerar exposição, pré-condições, controlos e impacto.

## Tríade CIA

1. **Confidencialidade:** apenas entidades autorizadas acedem à informação.
2. **Integridade:** a informação e os sistemas mantêm-se corretos e não são alterados indevidamente.
3. **Disponibilidade:** sistemas e dados estão acessíveis quando necessários.

Uma falha pode afetar uma ou várias dimensões. Por exemplo, SQL Injection pode permitir acesso indevido a dados (confidencialidade), alteração de registos (integridade) ou indisponibilidade, dependendo do contexto.

## Boas práticas

- Aplicar atualizações de segurança e remover componentes sem suporte.
- Usar autenticação multifator quando disponível.
- Aplicar privilégio mínimo e separar contas administrativas.
- Guardar segredos em gestores próprios; nunca os colocar no código ou repositório.
- Validar entradas e usar APIs seguras; em SQL, preferir consultas parametrizadas.
- Encriptar dados em trânsito e, quando apropriado, em repouso.
- Fazer cópias de segurança e testar a recuperação.
- Centralizar registos, monitorizar eventos e proteger logs contra exposição.
- Segmentar redes e limitar serviços expostos.
- Rever dependências, permissões e configurações antes de produção.
- Definir processo de resposta a incidentes e gestão de vulnerabilidades.

## SQL Injection

SQL Injection ocorre quando dados controlados pelo utilizador são incorporados numa instrução SQL como parte da própria sintaxe, em vez de serem tratados como valores.

**Exemplo vulnerável:**

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
```

**Abordagem recomendada (parametrização):**

```python
cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password_hash = ?",
    (username, password_hash)
)
```

A parametrização separa a instrução SQL dos valores fornecidos. Em aplicações reais, palavras-passe devem ser armazenadas com algoritmos próprios de hashing de passwords, com salt, e não em texto simples. A demonstração deste repositório é deliberadamente simplificada e não é um sistema de autenticação para produção.

Referências:
- CWE-89: Improper Neutralization of Special Elements used in an SQL Command: https://cwe.mitre.org/data/definitions/89.html
- OWASP Top 10 – A03 Injection: https://owasp.org/Top10/A03_2021-Injection/

## MITRE ATT&CK

MITRE ATT&CK é uma base de conhecimento de táticas e técnicas observadas em comportamentos adversários. O mapeamento depende do cenário e não deve ser feito apenas porque uma vulnerabilidade existe.

Para um cenário de exploração de uma aplicação exposta publicamente, a técnica **T1190 – Exploit Public-Facing Application** pode ser relevante: https://attack.mitre.org/techniques/T1190/

Não confundir CWE (fraqueza), CVE (identificador de vulnerabilidade divulgada) e ATT&CK (comportamento/técnica adversária).

## Referenciais

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE: https://cwe.mitre.org/
- MITRE ATT&CK: https://attack.mitre.org/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
