"""Pass 59 round 16: NpcTalk watches the character Humanoid.Died and CharacterAdded per player."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('NpcTalk'):
            s=H.text(p)
            for needle in (
                '-- Pass 59 target 4: a dead body drops its talk hold at once, not only after CharacterRemoving.',
                'local playerLifeLinks = {}',
                'local function watchPlayerLife(player)',
                'local function watchCharacter(character)',
                'resetPlayerTalk(player)',
                'return character and character:FindFirstChildOfClass("Humanoid")',
                'return hum.Died:Connect(function()\n\t\t\t\t\tresetPlayerTalk(player)\n\t\t\t\tend)',
                'return player.CharacterAdded:Connect(function(character)',
                'watchCharacter(player.Character)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
