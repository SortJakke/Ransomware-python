# Python Ransomware — Educational Lab

Projeto desenvolvido em Python como parte de uma atividade prática de um bootcamp de Cibersegurança. O objetivo é compreender, em ambiente controlado, o funcionamento básico de um ransomware, explorando conceitos de criptografia simétrica e manipulação de arquivos.

> **Aviso:** Este projeto possui finalidade exclusivamente educacional. Sua execução deve ser restrita a um ambiente de testes isolado, utilizando arquivos descartáveis. Não execute em sistemas ou arquivos de terceiros.

## Objetivos

- Compreender o funcionamento básico de um ransomware.
- Aplicar conceitos de criptografia simétrica utilizando Python.
- Explorar a geração e o armazenamento de chaves criptográficas.
- Implementar processos de criptografia e descriptografia de arquivos.
- Compreender os riscos associados à perda de chaves criptográficas.

## Tecnologias utilizadas

- **Python 3** — linguagem de programação.
- **Cryptography** — biblioteca utilizada para operações criptográficas.
- **Fernet** — implementação de criptografia simétrica autenticada.

## Estrutura do projeto

```text
Ransomware-python/
│
├── test_files/          # Arquivos utilizados no laboratório
│
├── encrypt.py           # Script de criptografia
├── decrypt.py           # Script de descriptografia
│
├── encrypt_key.key      # Chave criptográfica gerada
└── REED_THIS.txt        # Mensagem de resgate gerada
```

_Os dois últimos arquivos são gerados durante a execução do script de criptografia._

## Funcionamento

O projeto é dividido em dois scripts principais:

### 1. Criptografia — encrypt.py

Responsável pelo processo de criptografia dos arquivos de teste.

Etapas do processo:

1. **Geração da chave:** utiliza `Fernet.generate_key()` para criar uma chave criptográfica.
2. **Armazenamento:** salva a chave gerada no arquivo `encrypt_key.key`.
3. **Identificação dos arquivos:** percorre o diretório `test_files/` para localizar os arquivos que serão processados.
4. **Criptografia:** utiliza o Fernet para criptografar individualmente o conteúdo dos arquivos.
5. **Mensagem de resgate:** cria o arquivo `REED_THIS.txt` informando que os arquivos foram criptografados.

### 2. Descriptografia — decrypt.py

Responsável pela restauração dos arquivos anteriormente criptografados.

Etapas do processo:

1. **Carregamento da chave:** recupera a chave armazenada em `encrypt_key.key`.
2. **Identificação dos arquivos:** percorre o diretório `test_files/`.
3. **Descriptografia:** utiliza a chave original para restaurar o conteúdo dos arquivos.
4. **Confirmação:** exibe uma mensagem informando a conclusão do processo.

## Pré-requisitos

- Python 3 instalado.
- Biblioteca `cryptography`.

Instale a dependência utilizando o comando:

```bash
pip install cryptography
```

## Ambiente de testes

O diretório `test_files/` deve conter exclusivamente cópias descartáveis de arquivos destinados ao laboratório.

A execução deve ocorrer a partir do diretório raiz do projeto, respeitando a estrutura de arquivos apresentada anteriormente.

## Conceitos estudados

- Criptografia simétrica.
- Geração e gerenciamento de chaves criptográficas.
- Biblioteca Fernet.
- Manipulação de arquivos em Python.
- Percorrimento de diretórios com `os.walk()`.
- Processos de criptografia e descriptografia.
- Riscos relacionados ao comprometimento ou à perda de chaves.

## Limitações e considerações

- A chave criptográfica é gerada novamente a cada execução do script de criptografia.
- A perda ou substituição da chave original pode impossibilitar a recuperação dos arquivos.
- O programa trabalha exclusivamente com o diretório `test_files/` definido no código.
- O projeto não implementa mecanismos de persistência, comunicação com servidores externos ou exfiltração de dados.

**Atenção:** não execute novamente o script de criptografia sobre arquivos já criptografados. A geração de uma nova chave pode impedir sua recuperação.

## Como se prevenir contra ataques de Ransomware

Ransomware é uma ameaça que pode comprometer a disponibilidade de arquivos e sistemas por meio da criptografia não autorizada de dados. Algumas medidas ajudam a reduzir significativamente os riscos de infecção e os impactos de um eventual ataque.

### Medidas preventivas

- **Mantenha backups regulares:** realize cópias de segurança periódicas e mantenha pelo menos uma cópia offline ou isolada da rede. Teste regularmente a restauração desses backups.
- **Mantenha sistemas atualizados:** instale atualizações de segurança do sistema operacional, aplicativos e softwares utilizados para corrigir vulnerabilidades conhecidas.
- **Utilize soluções de segurança:** mantenha antivírus e ferramentas de proteção de endpoints atualizados, com monitoramento e proteção em tempo real habilitados.
- **Tenha cuidado com e-mails e anexos:** evite abrir links, arquivos ou anexos provenientes de remetentes desconhecidos ou suspeitos.
- **Evite softwares de origem duvidosa:** baixe programas somente de fontes oficiais e confiáveis.
- **Utilize autenticação multifator (MFA):** habilite MFA nas contas e serviços que oferecem esse recurso, especialmente nos acessos administrativos e remotos.
- **Aplique o princípio do menor privilégio:** utilize contas sem privilégios administrativos para atividades cotidianas e conceda permissões somente quando necessário.
- **Monitore atividades suspeitas:** fique atento a comportamentos incomuns, como alterações massivas de arquivos, processos desconhecidos e atividades inesperadas no sistema.

### O que fazer em caso de suspeita de infecção?

1. **Isole o dispositivo:** desconecte-o da rede para reduzir a possibilidade de propagação para outros sistemas.
2. **Não apague evidências:** preserve arquivos, registros e informações que possam auxiliar na investigação do incidente.
3. **Comunique o incidente:** informe imediatamente a equipe responsável pela segurança da informação ou suporte técnico.
4. **Não tente recuperar os arquivos indiscriminadamente:** evite executar ferramentas desconhecidas ou modificar os arquivos comprometidos.
5. **Realize a recuperação com segurança:** após identificar e eliminar a ameaça, utilize backups confiáveis para restaurar os dados.
6. **Investigue a origem:** identifique o possível vetor de infecção e corrija as vulnerabilidades que permitiram o incidente.

> **Importante:** pagar o resgate não garante a recuperação dos arquivos e pode incentivar novas atividades criminosas. A prevenção, a preparação e a existência de backups confiáveis são fundamentais para reduzir os impactos de um ataque.

## Disclaimer

Este repositório foi desenvolvido exclusivamente para fins educacionais, como parte dos estudos em Cibersegurança.

O código não deve ser utilizado para comprometer sistemas, criptografar arquivos sem autorização ou realizar qualquer atividade maliciosa.

O autor não se responsabiliza pelo uso indevido deste projeto.
