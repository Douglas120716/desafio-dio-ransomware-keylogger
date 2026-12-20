# Análise de risco — Ransomware e Keylogger

## Ransomware
Ransomware é uma categoria de malware que pode negar acesso a dados, inclusive por criptografia, e exigir pagamento. Impactos incluem interrupção operacional, perda de dados, custos de recuperação e possível exposição de informações.

**Vetores de entrada possíveis:** anexos e links maliciosos, software desatualizado, credenciais comprometidas, acesso remoto mal protegido e programas de fontes não confiáveis.

**Sinais de alerta:** muitos arquivos deixam de abrir ou mudam de extensão, notas de resgate inesperadas, alertas de segurança, atividade incomum de leitura/gravação e ferramentas de proteção desativadas sem autorização.

## Keylogger
Um keylogger registra teclas digitadas. Em contexto malicioso, pode tentar obter credenciais, mensagens e informações privadas.

**Riscos:** roubo de contas, exposição de dados pessoais e comprometimento de serviços que reutilizam senhas.

**Sinais de alerta:** processos ou programas desconhecidos, alertas de segurança e logins que o usuário não reconhece. A ausência desses sinais não garante que um dispositivo esteja limpo.

## Escopo deste laboratório
O script de ransomware criptografa somente cópias de arquivos fictícios criados em `laboratorio_ransomware/originais_de_teste/`; os originais permanecem intactos. A chave é criada localmente para permitir a recuperação. O script de keylogger registra uma lista fixa de eventos fictícios, sem monitorar dispositivos de entrada.

## Matriz resumida

| Ameaça | Ativo em risco | Impacto possível | Controles |
|---|---|---|---|
| Ransomware | Disponibilidade e integridade dos arquivos | Interrupção e perda de acesso | Backups isolados, atualizações, EDR/antivírus, menor privilégio |
| Keylogger | Credenciais e privacidade | Sequestro de contas e exposição de dados | Proteção de endpoint, MFA, downloads confiáveis e revisão de processos |

## Conclusão
A defesa deve combinar prevenção, detecção e recuperação. Backups isolados e testados reduzem o impacto; atualizações, autenticação multifator, privilégio mínimo e conscientização ajudam a reduzir a probabilidade de incidentes.
