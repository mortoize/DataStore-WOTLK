"""Reviewed HU terminology and bounded, addon-owned button captions (Lua 5.1)."""
import unittest
from test_localization import runtime

CASES = [('Quest history successfully retrieved!', 'Questelőzmény sikeresen lekérve!'), ('Broadcast my profession links to guild at logon', 'Szakmalinkjeim megosztása a guilddel belépéskor'), ("Your alts' known profession links will be sent on the guild channel 5 seconds after logon.", 'Az altok ismert szakmalinkjei belépés után 5 másodperccel a guildcsatornára kerülnek.'), ('Nothing will be sent at all. Disabling this option considerably decreases network traffic on the guild channel.', 'Nem küld adatot. A beállítás kikapcsolása jelentősen csökkenti a guildcsatorna adatforgalmát.'), ("Automatically clear guild members' equipment", 'Guildtagok felszerelésadatainak automatikus törlése'), ('Broadcast my average item level to guild at logon', 'Átlagos item level megosztása a guilddel belépéskor'), ("Clear guild members' equipment", 'Guildtagok felszerelésadatainak törlése'), ("To save memory, local guild members' inventories are cleared every time you login.", 'Memóriatakarékosságból a helyi guildtagok felszerelésadatai minden belépéskor törlődnek.'), ("Your guild mates' equipment remains in the database, and is visible even if they are offline.", 'A guildtagok felszerelése az adatbázisban marad, és offline is látható.'), ("Your alts' average item level will be sent on the guild channel at logon.", 'Az altok átlagos item level értéke belépéskor a guildcsatornára kerül.'), ('Turned-in quests are saved into the history, to make sure it remains constantly valid.', 'A leadott questek az előzményekbe kerülnek, így a lista naprakész marad.'), ('The quest history will remain in its current state, either empty or outdated.', 'A questelőzmény a jelenlegi, üres vagy elavult állapotában marad.'), ('Auto-Update Quest History', 'Questelőzmény automatikus frissítése'), ("A character's quest history will be refreshed every time you login with that character.", 'A karakter questelőzménye minden belépéskor frissül.'), ('The quest history will remain in its current state, either empty or outdated.', 'A questelőzmény a jelenlegi, üres vagy elavult állapotában marad.')]
ALIASES = []
HAS_BUTTON_LAYOUT = False

def client():
    v=runtime('huHU')
    if v.globals().L is None:v.globals().L=v.globals().A.Locale
    return v

class TerminologyLayoutTests(unittest.TestCase):
    def test_game_terms_ignore_obsolete_inline_hungarian(self):
        v=client()
        for i,term in enumerate(('Guild','Main','Alt','Class','Spec','Spell','Talent','Glyph','Quest','Loot','Cooldown','Premade','Healer','Tank','Strength','Armor Penetration')):
            with self.subTest(case=i):
                v.globals().term=term
                self.assertEqual(v.eval('L:Text(term,"Elavult magyarítás")'),term)

    def test_reviewed_hungarian_reaches_legacy_and_catalog_paths(self):
        v=client();g=v.globals()
        for i,(english,expected) in enumerate(CASES):
            with self.subTest(case=i):
                g.english=english;g.expected=expected
                self.assertEqual(v.eval('L:Text(english,"obsolete translation")'),expected)
                self.assertEqual(v.eval('L:TextID(L.englishIndex[english])'),expected)
                self.assertEqual(v.eval('L:Source(english)'),expected)

    def test_unreviewed_manual_text_and_non_hungarian_locale_keep_their_contract(self):
        v=client();g=v.globals()
        self.assertEqual(v.eval('L:Text("Uncatalogued local caption","Egyedi felirat")'),'Egyedi felirat')
        for i,(english,_) in enumerate(CASES):
            with self.subTest(case=i):
                g.english=english
                for code in ('enUS','deDE','frFR','ruRU','zhCN'):
                    g.code=code
                    self.assertEqual(v.eval('L:Text(english,"obsolete translation",code)'),v.eval('L:TextID(L.englishIndex[english],code)'))
        self.assertEqual(v.eval('GetLocale()'),'huHU')


if __name__=='__main__':unittest.main()
