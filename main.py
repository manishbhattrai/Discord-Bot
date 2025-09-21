from logging import exception

import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()

token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix = '!', intents=intents)

disc_role = 'mod'

@bot.event
async def on_ready():
    print(f"We are ready to go. {bot.user.name}")

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server!, {member.name}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "noob" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} watch your mouth.")

    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.mention}!")

@bot.command()
async def about(ctx):
    await ctx.send(f"{ctx.author.mention} this server is made for watching movies!")


@bot.command()
async def assign(ctx):

    role = discord.utils.get(ctx.guild.roles, name=disc_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {role}!")

    else:
        await ctx.send("Role doesnot exists.")




'''Example usage: !addrole @user mod(available roles)'''
@bot.command()
@commands.has_permissions(manage_roles=True)  # Only allow users with 'Manage Roles' permission
async def addrole(ctx, member:discord.Member, role_name:str):

    role = discord.utils.get(ctx.guild.roles, name=role_name)

    if role is None:
        await ctx.send("Role doesn't exist.")
        return

    if role in member.roles:
        await ctx.send(f"{member.mention} already has the '{role.name}' role.")
        return
    try:
        await member.add_roles(role)
        await ctx.send(f"{member.mention} is now assigned to {role.name}!")

    except discord.Forbidden:
        await ctx.send("You don't have permission to do that.")

    except Exception as e:
        await ctx.send(f"failed to add role: {e}")


'''Example usage: !removerole @user mod(available roles)'''
@bot.command()
@commands.has_permissions(manage_roles=True)  # Only allow users with 'Manage Roles' permission
async def removerole(ctx, member:discord.Member, role_name:str):

    role = discord.utils.get(ctx.guild.roles, name=role_name)

    if role is None:
        await ctx.send("Role doesn't exist.")
        return

    if role not in member.roles:
        await ctx.send(f"{member.mention} does not have the '{role.name}' role.")
        return

    try:
        await member.remove_roles(role)
        await ctx.send(f"{member.mention} is now removed from {role.name}!")

    except discord.Forbidden:
        await ctx.send("You don't have permission to do that.")

    except Exception as e:
        await ctx.send(f"failed to remove role: {e}")


@bot.command()
async def remove(ctx):

    role = discord.utils.get(ctx.guild.roles, name=disc_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} is now removed from {role}!")

    else:
        await ctx.send("Role doesnot exists.")


bot.run(token, log_handler=handler, log_level=logging.DEBUG)