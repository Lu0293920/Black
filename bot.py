import discord
from discord.ext import commands, tasks
import json
from datetime import datetime

# ===== CONFIGURAÇÕES =====
TOKEN = "DISCORD_BOT_TOKEN"  # Token do bot
CANAL_RANKING_ID = 11111111111111111  # ID do canal de ranking

# IDs dos cargos de premiação
ROLE_TOP1 = 2222222222222222222  # Coloque o ID do cargo para o 1º lugar
ROLE_TOP2 = 3333333333333333333  # Coloque o ID do cargo para o 2º lugar
ROLE_TOP3 = 4444444444444444444  # Coloque o ID do cargo para o 3º lugar

# ===== INTENTS =====
intents = discord.Intents.default()
intents.voice_states = True
intents.members = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ===== DADOS =====
DATA_FILE = "data.json"

def carregar_dados():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def salvar_dados(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

dados = carregar_dados()
usuarios_em_call = {}

# ===== EVENTO: ENTROU/SAIU DA CALL =====
@bot.event
async def on_voice_state_update(member, before, after):
    # Ignora bots
    if member.bot:
        return

    user_id = str(member.id)

    # Entrou na call
    if before.channel is None and after.channel is not None:
        usuarios_em_call[user_id] = datetime.now()

    # Saiu da call
    elif before.channel is not None and after.channel is None:
        if user_id in usuarios_em_call:
            tempo_na_call = datetime.now() - usuarios_em_call[user_id]
            segundos = int(tempo_na_call.total_seconds())

            dados[user_id] = dados.get(user_id, 0) + segundos
            salvar_dados(dados)
            del usuarios_em_call[user_id]

# ===== TAREFA SEMANAL =====
@tasks.loop(hours=168)  # 168 horas = 7 dias
async def publicar_ranking():
    await bot.wait_until_ready()
    canal = bot.get_channel(CANAL_RANKING_ID)
    if canal is None:
        return

    if not dados:
        await canal.send("Nenhum dado de tempo em call registrado nesta semana 😅")
        return

    # Ordena top 5
    top = sorted(
    [(uid, tempo) for uid, tempo in dados.items() if tempo > 0],
    key=lambda x: x[1],
    reverse=True
)[:5]


    ranking_msg = "**🏆 RANKING SEMANAL DE TEMPO EM CALL 🕒**\n\n"
    for i, (user_id, segundos) in enumerate(top, start=1):
        horas = segundos // 3600
        minutos = (segundos % 3600) // 60
        user = await bot.fetch_user(int(user_id))
        ranking_msg += f"**#{i}** - {user.name} → {horas}h {minutos}min\n"

    ranking_msg += "\n🎉 Parabéns a todos que estão movimentando o servidor!"

    await canal.send(ranking_msg)

    # Premiar Top 3
    guild = canal.guild
    role1 = guild.get_role(ROLE_TOP1)
    role2 = guild.get_role(ROLE_TOP2)
    role3 = guild.get_role(ROLE_TOP3)

    # Remove cargos anteriores dos membros
    for membro in guild.members:
        for role in [role1, role2, role3]:
            if role in membro.roles:
                await membro.remove_roles(role, reason="Reset semanal do ranking")

    # Adiciona cargos novos aos top 3
    for i, (user_id, _) in enumerate(top[:3], start=1):
        membro = guild.get_member(int(user_id))
        if membro:
            if i == 1 and role1:
                await membro.add_roles(role1, reason="Top 1 da semana 🎖️")
            elif i == 2 and role2:
                await membro.add_roles(role2, reason="Top 2 da semana 🥈")
            elif i == 3 and role3:
                await membro.add_roles(role3, reason="Top 3 da semana 🥉")

    # Zera dados semanais
    dados.clear()
    salvar_dados(dados)

# ===== COMANDO MANUAL =====
@bot.command()
async def ranking(ctx):
    await publicar_ranking()

# ===== INICIALIZAÇÃO =====
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    publicar_ranking.start()

bot.run(TOKEN)
