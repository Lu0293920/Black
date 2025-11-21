🏆 Discord Voice Ranking Bot

Um bot de Discord desenvolvido em Python que monitora o tempo que os usuários passam em canais de voz, gera um ranking semanal automático e premia os membros mais ativos com cargos exclusivos.

🚀 Funcionalidades

🕒 Monitoramento de Voz: Contabiliza o tempo exato que cada usuário passa conectado em canais de voz (ignorando bots).

📊 Ranking Semanal: Publica automaticamente (a cada 7 dias) um Top 5 dos usuários mais ativos em um canal específico.

🏅 Premiação Automática: - Remove os cargos dos vencedores da semana anterior.

Atribui cargos de destaque (Ouro, Prata, Bronze) para o Top 1, 2 e 3 da semana atual.

💾 Persistência de Dados: Salva o progresso em um arquivo data.json, garantindo que os dados não sejam perdidos se o bot reiniciar.

📢 Comando Manual: Permite forçar a publicação do ranking a qualquer momento com !ranking.

🛠️ Tecnologias Utilizadas

Python 3.8+

Discord.py (Biblioteca de interação com a API do Discord)

JSON (Para armazenamento de dados local)

📋 Pré-requisitos

Antes de rodar o bot, você precisa ter o Python instalado e a biblioteca do Discord:

pip install discord.py


⚙️ Configuração

Abra o arquivo principal do bot e edite a seção de CONFIGURAÇÕES com os IDs do seu servidor:

# No arquivo do bot:
TOKEN = "SEU_TOKEN_DO_DISCORD_AQUI"  # Pegue no Developer Portal
CANAL_RANKING_ID = 123456789012345678  # ID do canal de texto onde o ranking será postado

# IDs dos cargos de premiação (Crie esses cargos no seu servidor)
ROLE_TOP1 = 111111111111111111 
ROLE_TOP2 = 222222222222222222 
ROLE_TOP3 = 333333333333333333 


🔍 Como pegar os IDs no Discord?

Vá em Configurações de Usuário > Avançado.

Ative o Modo Desenvolvedor.

Clique com o botão direito em qualquer Canal ou Cargo e selecione "Copiar ID".

⚡ Como Rodar

Clone este repositório ou baixe os arquivos.

Certifique-se de que o bot tem as permissões necessárias no Portal do Desenvolvedor (Intents):

✅ Presence Intent

✅ Server Members Intent

✅ Message Content Intent

Execute o bot:

python nome_do_seu_arquivo.py


O console exibirá: ✅ Bot conectado como NomeDoBot#1234.

🤖 Comandos

Comando

Descrição

!ranking

Força a publicação do ranking atual e reseta a contagem (Use com cautela).

📝 Notas Importantes

Contagem de Tempo: O tempo só é contabilizado quando o usuário sai da call ou quando o bot reinicia/verifica.

Reset Semanal: O bot está configurado para rodar o ciclo (@tasks.loop) a cada 168 horas (7 dias).

Permissões do Bot: No seu servidor, certifique-se de que o cargo do Bot esteja acima dos cargos de premiação (Top 1, 2, 3) na lista de cargos, caso contrário ele não conseguirá gerenciar os cargos dos membros.

Desenvolvido para engajar a comunidade! 🎮