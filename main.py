import discord
from discord.ext import commands
import os,random

intents = discord.Intents.default()
intents.message_content = True 

bot= commands.Bot (command_prefix="!",intents=intents)

@bot.event 
async def on_ready():
    print(f"Hemos iniciado sesion como {bot.user}")

@bot.command()
async def ayuda(ctx):
    lista = ", ".join([cmd.name for cmd in bot.commands])
    await ctx.send(f"Estos son los comandos que puedes usar: {lista}")

@bot.command()
async def info(ctx):
    with open('conta.jpg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture,)
    await ctx.send('La contaminación provoca daños a la salud, al aire, agua y suelo, y contribuye al cambio climático y la pérdida de biodiversidad.')

@bot.command()
async def soluciones(ctx):
    img_name =random.choice(os.listdir('soluciones'))
    with open(f'soluciones/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)
    await ctx.send("Podrias ayudarnos,reciclando,recogiendo basura y plantando ")

@bot.command()
async def tip(ctx):
    await ctx.send ("🌍 Tip del día: Apaga las luces cuando no las uses para ahorrar energía.")
@bot.command()
async def gracias(ctx):
    await ctx.send("Gracias por ayudar a la causa")
 


bot.run("Tu Token")
