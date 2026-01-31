# -*- coding: utf-8 -*-
import discord
from discord.ext import commands
import requests
import asyncio
import config # config.py dosyasını içe aktarıyoruz

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="/", intents=intents)

def sunucu_komut_gonder(islem):
    url = f"{config.PANEL_URL}/api/client/servers/{config.SERVER_ID}/power"
    headers = {
        "Authorization": f"Bearer {config.API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    # signals: start, stop, restart, kill
    payload = {"signal": islem}

    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 204:
            return "basarili", ""
        
        try:
            hata_detayi = response.json()
            mesaj = hata_detayi['errors'][0]['detail']
        except:
            mesaj = response.text
        return "hata", mesaj
    except Exception as e:
        return "hata", str(e)

@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.watching, 
        name=config.DURUM_MESAJI
    ))
    print(f'-----------------------------------')
    print(f'{bot.user} sistemi aktif!')
    print(f'{config.ACILIS_MESAJI}')
    print(f'-----------------------------------')

@bot.command()
async def sunucubaslat(ctx):
    embed = discord.Embed(title="🚀 Sunucu Başlatma", description="Sinyal gönderiliyor...", color=discord.Color.blue())
    mesaj_obj = await ctx.send(embed=embed)
    
    durum, hata = sunucu_komut_gonder("start")
    if durum == "basarili":
        new_embed = discord.Embed(title="✅ Başarılı", description="Sunucu başlatma komutu iletildi.", color=discord.Color.green())
        await mesaj_obj.edit(embed=new_embed)
    else:
        new_embed = discord.Embed(title="❌ Hata", description=f"Hata Mesajı: `{hata}`", color=discord.Color.red())
        await mesaj_obj.edit(embed=new_embed)

@bot.command()
async def sunucudurdur(ctx):
    embed = discord.Embed(title="🛑 Sunucu Durdurma", description="Sinyal gönderiliyor...", color=discord.Color.blue())
    mesaj_obj = await ctx.send(embed=embed)
    
    durum, hata = sunucu_komut_gonder("stop")
    if durum == "basarili":
        new_embed = discord.Embed(title="✅ Başarılı", description="Sunucu durdurma komutu iletildi.", color=discord.Color.orange())
        await mesaj_obj.edit(embed=new_embed)
    else:
        new_embed = discord.Embed(title="❌ Hata", description=f"Hata Mesajı: `{hata}`", color=discord.Color.red())
        await mesaj_obj.edit(embed=new_embed)

@bot.command()
async def sunucureset(ctx):
    embed = discord.Embed(title="♻️ Yeniden Başlatma", description="Sinyal gönderiliyor...", color=discord.Color.blue())
    mesaj_obj = await ctx.send(embed=embed)
    
    durum, hata = sunucu_komut_gonder("restart")
    if durum == "basarili":
        new_embed = discord.Embed(title="✅ Başarılı", description="Sunucu yeniden başlatma komutu iletildi.", color=discord.Color.green())
        await mesaj_obj.edit(embed=new_embed)
    else:
        new_embed = discord.Embed(title="❌ Hata", description=f"Hata Mesajı: `{hata}`", color=discord.Color.red())
        await mesaj_obj.edit(embed=new_embed)

@bot.command()
async def sunucukill(ctx):
    embed = discord.Embed(title="⚠️ Sunucu KILL", description="Sinyal gönderiliyor...", color=discord.Color.dark_red())
    mesaj_obj = await ctx.send(embed=embed)
    
    durum, hata = sunucu_komut_gonder("kill")
    if durum == "basarili":
        new_embed = discord.Embed(title="💀 Sunucu Kapatıldı", description="Zorla kapatma (Kill) işlemi başarılı.", color=discord.Color.red())
        await mesaj_obj.edit(embed=new_embed)
    else:
        new_embed = discord.Embed(title="❌ Hata", description=f"Hata Mesajı: `{hata}`", color=discord.Color.red())
        await mesaj_obj.edit(embed=new_embed)

bot.run(config.TOKEN)