import discord
import random
import os
import requests
from discord.ext import commands
from discord.ext import tasks



intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hai fatto l\'accesso come {bot.user}')


@bot.command()
async def inquinamento(ctx):
    inquinamento_n = random.randint(1, 5)
    if inquinamento_n == 1:
        lista_inquinamento_aria = ["Emissioni dei veicoli a motore (auto, moto, camion)", "Industrie e centrali elettriche a combustibili fossili", "Riscaldamenti domestici a gasolio, carbone o legna"]
        await ctx.send("Uno dei principali fattori dell'inquinamento dell'aria è: " + random.choice(lista_inquinamento_aria))
    elif inquinamento_n == 2:
        lista_inquinamento_acqua = ["Sversamenti industriali e chimici", "Scarichi fognari non trattati", "Microplastiche e plastica in generale"]
        await ctx.send("Uno dei principali fattori dell'inquinamento dell'acqua è: " + random.choice(lista_inquinamento_acqua))
    elif inquinamento_n == 3:
        lista_inquinamento_terra = ["Discariche abusive", "Rifiuti elettronici (e‑waste)", "Pesticidi e diserbanti"]
        await ctx.send("Uno dei principali fattori dell'inquinamento della terra è: " + random.choice(lista_inquinamento_terra))
    elif inquinamento_n == 4:
        lista_inquinamento_acustico = ["Traffico urbano", "Aeroporti", "Cantieri"]
        await ctx.send("Uno dei principali fattori dell'inquinamento acustico è: " + random.choice(lista_inquinamento_acustico))
    elif inquinamento_n == 5:
        lista_inquinamento_luminoso = ["Illuminazione pubblica eccessiva", "Insegne luminose", "Impianti sportivi illuminati di notte"]
        await ctx.send("Uno dei principali fattori dell'inquinamento luminoso è: " + random.choice(lista_inquinamento_luminoso))

bot.run("YOUR_BOT_TOKEN")
