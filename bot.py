#made by neosnapp 
import discord
from discord.ext import commands
import subprocess
import os
import tempfile
import asyncio


BOT_TOKEN = "PUT YOUR TOKEN HERE"

# Discord bot configuration
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='.', intents=intents, help_command=None)

# Path to Prometheus
PROMETHEUS_PATH = os.path.dirname(os.path.abspath(__file__))
CLI_PATH = os.path.join(PROMETHEUS_PATH, 'cli.lua')

# Preset options
PRESETS = {
    'weak': 'Weak',
    'medium': 'Medium',
    'strong': 'Strong',
    'minify': 'Minify'
}

@bot.event
async def on_ready():
    print(f'Bot is ready! Logged in as {bot.user.name}')
    print(f'Bot ID: {bot.user.id}')
    print('------')

class PresetView(discord.ui.View):
    def __init__(self, code, author_id):
        super().__init__(timeout=180)
        self.code = code
        self.author_id = author_id
    
    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.author_id:
            await interaction.response.send_message('❌ This is not your obfuscation request!', ephemeral=True)
            return False
        return True
    
    @discord.ui.button(label='Weak', style=discord.ButtonStyle.success, emoji='🟢')
    async def weak_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer()
        await process_obfuscation(interaction, self.code, 'Weak')
        self.stop()
    
    @discord.ui.button(label='Medium', style=discord.ButtonStyle.primary, emoji='🟡')
    async def medium_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer()
        await process_obfuscation(interaction, self.code, 'Medium')
        self.stop()
    
    @discord.ui.button(label='Strong', style=discord.ButtonStyle.danger, emoji='🔴')
    async def strong_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer()
        await process_obfuscation(interaction, self.code, 'Strong')
        self.stop()
    
    @discord.ui.button(label='Minify', style=discord.ButtonStyle.secondary, emoji='📦')
    async def minify_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer()
        await process_obfuscation(interaction, self.code, 'Minify')
        self.stop()

async def process_obfuscation(interaction, code, preset):
    """Process the obfuscation with selected preset"""
    processing_msg = await interaction.followup.send(f'⏳ Obfuscating with **{preset}** preset...')
    
    try:
        # Create temporary files for input and output
        with tempfile.NamedTemporaryFile(mode='w', suffix='.lua', delete=False, encoding='utf-8') as input_file:
            input_file.write(code)
            input_path = input_file.name
        
        output_path = input_path.replace('.lua', '.obfuscated.lua')
        
        # Run Prometheus obfuscator
        process = await asyncio.create_subprocess_exec(
            'lua',
            CLI_PATH,
            '--preset', preset,
            input_path,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=PROMETHEUS_PATH
        )
        
        stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=60.0)
        
        # Check if obfuscation was successful
        if process.returncode == 0 and os.path.exists(output_path):
            # Read obfuscated code
            with open(output_path, 'r', encoding='utf-8') as f:
                obfuscated_code = f.read()
            
            # Delete processing message
            await processing_msg.delete()
            
            # Send obfuscated code
            if len(obfuscated_code) <= 1900:
                await interaction.followup.send(f'✅ **Obfuscated with {preset}:**\n```lua\n{obfuscated_code}\n```')
            else:
                # If code is too long, send as file
                with open(output_path, 'rb') as f:
                    file = discord.File(f, filename=f'obfuscated_{preset.lower()}.lua')
                    await interaction.followup.send(f'✅ **Obfuscated with {preset} (file):**', file=file)
            
            # Clean up temporary files
            os.remove(input_path)
            os.remove(output_path)
        else:
            # Obfuscation failed
            error_msg = stderr.decode('utf-8') if stderr else 'Unknown error'
            await processing_msg.edit(content=f'❌ **Obfuscation failed:**\n```\n{error_msg[:1000]}\n```')
            
            # Clean up temporary files
            if os.path.exists(input_path):
                os.remove(input_path)
            if os.path.exists(output_path):
                os.remove(output_path)
    
    except asyncio.TimeoutError:
        await processing_msg.edit(content='❌ **Error:** Obfuscation timed out (60 seconds)')
    except Exception as e:
        await processing_msg.edit(content=f'❌ **Error:** {str(e)}')
        # Clean up on error
        if 'input_path' in locals() and os.path.exists(input_path):
            os.remove(input_path)
        if 'output_path' in locals() and os.path.exists(output_path):
            os.remove(output_path)

@bot.command(name='obf')
async def obfuscate(ctx, *, code: str = None):
    """
    Obfuscate Lua code using Prometheus
    Usage: .obf <lua_code>
    Or attach a .lua or .txt file
    """
    # Check for file attachments
    if ctx.message.attachments:
        attachment = ctx.message.attachments[0]
        
        # Check file extension
        if not (attachment.filename.endswith('.lua') or attachment.filename.endswith('.txt')):
            await ctx.send('❌ Please attach a `.lua` or `.txt` file!')
            return
        
        # Download and read the file
        try:
            file_content = await attachment.read()
            code = file_content.decode('utf-8')
        except Exception as e:
            await ctx.send(f'❌ **Error reading file:** {str(e)}')
            return
    
    # Check if code is provided
    if not code:
        await ctx.send('❌ Please provide Lua code or attach a `.lua`/`.txt` file!\nUsage: `.obf print("Hello")`')
        return
    
    # Remove code blocks if present
    if code.startswith('```'):
        code = code.strip('```')
        if code.startswith('lua\n'):
            code = code[4:]
        code = code.strip()
    
    # Show preset selection buttons
    view = PresetView(code, ctx.author.id)
    embed = discord.Embed(
        title="🔐 Select Obfuscation Preset",
        description="Choose the obfuscation strength:",
        color=discord.Color.blue()
    )
    embed.add_field(name="🟢 Weak", value="Light obfuscation, faster", inline=True)
    embed.add_field(name="🟡 Medium", value="Balanced obfuscation", inline=True)
    embed.add_field(name="🔴 Strong", value="Heavy obfuscation", inline=True)
    embed.add_field(name="📦 Minify", value="Minimize code size", inline=True)
    
    await ctx.send(embed=embed, view=view)

@bot.command(name='help')
async def help_command(ctx):
    """Show help message"""
    embed = discord.Embed(
        title="🔐 Prometheus Obfuscator Bot",
        description="A Discord bot for obfuscating Lua code using Prometheus",
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="📝 .obf <code>",
        value="Obfuscate Lua code with preset selection\nExample: `.obf print('Hello')`",
        inline=False
    )
    
    embed.add_field(
        name="📎 File Support",
        value="Attach `.lua` or `.txt` files:\n`.obf` (with file attached)",
        inline=False
    )
    
    embed.add_field(
        name="🎚️ Presets",
        value="🟢 **Weak** - Light obfuscation\n🟡 **Medium** - Balanced\n🔴 **Strong** - Heavy obfuscation\n📦 **Minify** - Minimize size",
        inline=False
    )
    
    embed.add_field(
        name="💡 Code Blocks",
        value="You can use code blocks:\n```\n.obf ```lua\nprint('Hello')\n```\n```",
        inline=False
    )
    
    embed.set_footer(text="Powered by Prometheus Lua Obfuscator")
    
    await ctx.send(embed=embed)

@bot.command(name='cmds')
async def commands_list(ctx):
    """Show available commands"""
    embed = discord.Embed(
        title="Commands",
        color=discord.Color.green()
    )
    
    embed.add_field(
        name=".obf",
        value="Obfuscate Lua code",
        inline=False
    )
    
    embed.add_field(
        name=".help",
        value="Show detailed help",
        inline=False
    )
    
    embed.add_field(
        name=".cmds",
        value="Show this list",
        inline=False
    )
    
    await ctx.send(embed=embed)

@obfuscate.error
async def obfuscate_error(ctx, error):
    """Handle errors in obfuscate command"""
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send('❌ Please provide Lua code or attach a file!\nUsage: `.obf print("Hello")`')
    else:
        await ctx.send(f'❌ **Error:** {str(error)}')

# Run the bot
if __name__ == '__main__':
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print('=' * 50)
        print('ERROR: Bot token not configured!')
        print('=' * 50)
        print('\nPlease edit bot.py and replace:')
        print('BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"')
        print('\nwith your actual bot token.')
        print('\nTo get a bot token:')
        print('1. Go to https://discord.com/developers/applications')
        print('2. Create a new application')
        print('3. Go to the "Bot" section')
        print('4. Click "Add Bot"')
        print('5. Enable "Message Content Intent"')
        print('6. Copy the token')
        print('=' * 50)
        input('\nPress Enter to exit...')
    else:
        print('Starting Prometheus Discord Bot...')
        print('Bot will be ready in a moment!')
        bot.run(BOT_TOKEN)
