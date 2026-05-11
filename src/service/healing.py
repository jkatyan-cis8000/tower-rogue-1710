"""Healing service for restoring player HP."""

from src.types import PlayerStats


class HealingService:
    """Service for healing the player."""
    
    def heal_player(self, player: PlayerStats, amount: int) -> PlayerStats:
        """Heal the player by the specified amount.
        
        Args:
            player: Current player stats
            amount: Amount to heal
        
        Returns:
            Updated player stats
        """
        new_hp = min(player.hp + amount, player.max_hp)
        return PlayerStats(hp=new_hp, max_hp=player.max_hp)
