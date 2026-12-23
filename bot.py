# discord.py kütüphanesini projeye dahil eder
import discord

# Client sınıfı ile bot oluşturulur. Intents.all() mesajları okumayı açar
c = discord.Client(intents=discord.Intents.all())

# Bot Discord'a başarıyla bağlanınca bu fonksiyon çalışır
@c.event
async def on_ready():
    print(f"{c.user} giriş yaptı")  # Konsola botun adını ve giriş yaptığını yazar

# Sunucuya her yeni mesaj geldiğinde bu fonksiyon çalışır
@c.event
async def on_message(m):
    # Botların kendi mesajlarına cevap vermesini engeller
    if m.author.bot:
        return

    # !komutlar yazılırsa bottaki komutları listeler
    if m.content.startswith("!komutlar"):
        await m.channel.send("Komutlar:\n!komutlar - komut listesini gösterir\n!haha - haha yazar\n!heh 50 - 50 kere hehe yazar")
        return

    # !heh yazılırsa hehe gönderir. !heh 50 gibi sayı verilirse o kadar tekrarlar
    if m.content.startswith("!haha"):
        n = int(m.content.split()[1]) if len(m.content.split()) > 1 else 1
        await m.channel.send("\n".join(["haha"] * n))

# Botu token ile çalıştırır. TOKENINI_BURAYA_YAZ yerine kendi tokenini yaz
c.run("YOUR_TOKEN_HERE")
