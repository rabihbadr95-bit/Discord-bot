import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="?", intents=intents)

FINE_CHANNEL_ID = 1523068620446372084
STAFF_ROLE_ID = 1506717159726780577

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def fine(ctx, member: discord.Member, amount: str, *, reason: str):
    if STAFF_ROLE_ID not in [role.id for role in ctx.author.roles]:
        return await ctx.send("❌ You don't have permission to use this command.")

    channel = bot.get_channel(FINE_CHANNEL_ID)

    if channel is None:
        return await ctx.send("❌ Fine channel not found.")

    embed = discord.Embed(
        title="🚫 New Fine Issued",
        color=discord.Color.red()
    )

    embed.add_field(name="User Fined", value=member.mention, inline=False)
    embed.add_field(name="Moderator", value=ctx.author.mention, inline=False)
    embed.add_field(name="Amount", value=f"{amount} Robux", inline=False)
    embed.add_field(name="Reason", value=reason, inline=False)

    await channel.send(
        f"{member.mention} has successfully been fined by {ctx.author.mention} for **{amount} Robux** because of **{reason}**.",
        embed=embed
    )

    await ctx.send("✅ Fine has been issued successfully.")

bot.run(os.getenv("MTUyMjIxNzAwNDQ5MTM0MTg3NA.G0Wd8M.cxmin_mJpRitG8-9DESNAmc-7U1gT9CiDeVnD0"))
