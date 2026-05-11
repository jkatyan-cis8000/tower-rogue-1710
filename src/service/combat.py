"""Combat service for resolving player-monster encounters."""

from src.types import PlayerStats, MonsterStats


class CombatService:
    """Service for resolving combat between player and monsters."""
    
    def resolve_combat(self, player: PlayerStats, monster: MonsterStats) -> PlayerStats:
        """Resolve combat: monster attacks player.
        
        Args:
            player: Player's current stats
            monster: Monster's stats
        
        Returns:
            Updated player stats after combat
        """
        new_hp = player.hp - monster.damage
        # Clamp to 0 minimum
        new_hp = max(0, new_hp)
        return PlayerStats(hp=new_hp, max_hp=player.max_hp)
