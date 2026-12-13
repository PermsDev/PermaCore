
import discord

from database.core.emoji_manager import get_emoji
from services.api.Outbound.clash import display_clash


class ClashInformationButton(discord.ui.Button):

    def __init__(self):
        super().__init__(
            label="Clash Information",
            emoji=get_emoji("ScrollBulletin"),
            style=discord.ButtonStyle.secondary,
            custom_id="league:clash_information",
        )

    async def callback(self, interaction: discord.Interaction):
        if interaction.guild_id is None or interaction.channel_id is None:
            await interaction.response.send_message(
                "This button can only be used inside a server channel.",
                ephemeral=True,
            )
            return

        await interaction.response.defer(ephemeral=True)

        try:
            await display_clash(
                action="information",
                guild_id=interaction.guild_id,
                channel_id=interaction.channel_id,
                user_id=interaction.user.id,
            )

            # await interaction.followup.send(
            #     "Clash Information has been displayed in this channel.",
            #     ephemeral=True,
            # )

        except Exception as error:
            await interaction.followup.send(
                f"Failed to display Clash Information: `{error}`",
                ephemeral=True,
            )
