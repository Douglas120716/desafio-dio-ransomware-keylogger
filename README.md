# Desafio DIO — Ransomware e Keylogger: laboratório educacional seguro

**Projeto educacional | Python | Cibersegurança defensiva**

## Objetivo
Estudar conceitos associados a ransomware e keylogger por meio de exemplos controlados, documentação de riscos e recomendações de defesa.

> **Limites de segurança:** o ransomware demonstrativo só processa arquivos de teste criados dentro da pasta `laboratorio_ransomware/`. A chave é gerada localmente e guardada nessa mesma pasta. O exemplo não percorre outras pastas, não apaga originais e não contém propagação, persistência, furtividade ou envio de dados. O exemplo de keylogger usa somente eventos fictícios definidos no código; não captura o teclado real.

## Conteúdo do repositório
- `ransomware/simulacao_segura.py`: cria dados de laboratório, criptografa cópias de teste usando Fernet, descriptografa as cópias e apresenta uma nota educativa.
- `keylogger/simulacao_segura.py`: grava uma sequência fixa de eventos fictícios em `.txt`.
- `docs/analise-de-risco.md`: conceitos, vetores de entrada, sinais e impactos.
- `docs/medidas-de-defesa.md`: prevenção, detecção, resposta e recuperação.

## Requisitos
- Python 3.9 ou superior.
- Dependência `cryptography`, listada em `requirements.txt`.

Instale a dependência:
```bash
python -m pip install -r requirements.txt
```

## Como executar

### Simulação de ransomware
Na pasta raiz do projeto:
```bash
python ransomware/simulacao_segura.py
```
No menu:
1. Criar arquivos fictícios e criptografar cópias de laboratório.
2. Descriptografar as cópias com a chave local.
3. Limpar somente a pasta de cópias criptografadas e a nota de demonstração.

Os arquivos originais de teste ficam em `laboratorio_ransomware/originais_de_teste/`. As cópias criptografadas ficam em `laboratorio_ransomware/copias_criptografadas/`. A chave fica em `laboratorio_ransomware/chave_teste.key`. Não mova nem compartilhe a chave se quiser testar a recuperação.

### Simulação de Keylogger
```bash
python keylogger/simulacao_segura.py
```
O resultado é salvo em `laboratorio_keylogger/eventos_ficticios.txt`. Nenhum teclado real é monitorado.

## Resultados esperados
- O script de ransomware cria arquivos de exemplo e cópias criptografadas que não podem ser lidas como texto simples.
- A opção de descriptografia restaura o conteúdo das cópias em uma pasta de recuperação, sem modificar os originais.
- A simulação de keylogger grava apenas os eventos fictícios definidos no script.
- A documentação descreve medidas de prevenção, detecção e resposta.

## Reflexão
A criptografia pode proteger dados quando usada legitimamente, mas ransomware abusa dela para negar acesso e extorquir vítimas. Backups isolados e testados, atualizações, menor privilégio, proteção de endpoint e resposta rápida reduzem o impacto. Ferramentas de registro de teclas também podem ser abusadas para roubar credenciais; por isso, o exemplo deste projeto evita capturar entradas reais.

## Limitações
Este projeto é uma simulação didática, não um produto de segurança. Não implementa furtividade, persistência, captura global de teclado, exfiltração ou envio automático de e-mails. O comportamento de criptografia é restrito a cópias de arquivos de teste criadas pelo próprio script.

## Checklist de aprendizagem
- [ ] Instalar a dependência com `requirements.txt`.
- [ ] Executar a opção 1 e observar os arquivos de laboratório.
- [ ] Executar a opção 2 e conferir o conteúdo recuperado.
- [ ] Executar a simulação de eventos fictícios.
- [ ] Ler os documentos de análise de risco e medidas de defesa.
- [ ] Registrar abaixo suas observações após os testes.

## Registro de observações
Preencha após executar os exemplos:
- **O que observei na simulação de ransomware:** _preencher_
- **Como confirmei a recuperação:** _preencher_
- **Por que o exemplo de keylogger não captura teclas reais:** _preencher_
- **Medidas defensivas que considero mais importantes:** _preencher_

## Licença
Material educacional para estudo e adaptação.
