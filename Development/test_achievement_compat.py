"""Actual Achievement module registration and link values on both runtimes."""
from pathlib import Path
from importlib import import_module
import os
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class AchievementCompatibilityTests(unittest.TestCase):
    def test_achievement_link_value_and_registration(self):
        archive = os.environ.get('DATASTORE_COMPAT_ARCHIVE')
        name = 'DataStore_Achievements/DataStore_Achievements.lua'
        if archive:
            with zipfile.ZipFile(archive) as z: data = z.read(name)
        else: data = (ROOT/'Source'/name).read_bytes()
        for backend in ('lua51', 'luajit21'):
            with self.subTest(backend=backend):
                vm = import_module('lupa.'+backend).LuaRuntime(encoding=None, unpack_returned_tuples=True)
                vm.execute(b'''DataStore={};format=string.format;floor=math.floor;ceil=math.ceil;mod=math.fmod;
                  methods={};marked={};libs={};events={};
                  function LibStub(name)return assert(libs[name],name)end
                  libs['AceAddon-3.0']={NewAddon=function()return {
                   RegisterEvent=function(_,name)events[name]=true end,
                   UnregisterEvent=function(_,name)events[name]=nil end}end}
                  libs['AceDB-3.0']={New=function()return {global={Characters={}}}end}
                  function DataStore:RegisterModule(name,addon,public)registered=name;methods=public end
                  function DataStore:SetCharacterBasedMethod(name)marked[name]=true end
                  function GetAchievementInfo()return 123,'Synthetic Achievement'end
                  function GetAchievementNumCriteria()return 0 end
                  function CreateFrame()return {Hide=function()end,Show=function()end,SetScript=function()end}end''')
                vm.execute(data)
                vm.execute(b'DataStore_Achievements:OnInitialize();DataStore_Achievements:OnEnable()')
                self.assertEqual(b'DataStore_Achievements', vm.globals().registered)
                self.assertTrue(vm.globals().marked[b'GetAchievementLink'])
                self.assertTrue(vm.globals().events[b'ACHIEVEMENT_EARNED'])
                vm.execute(b'''character={guid='ABC',Achievements={[123]=true},CompletionDates={[123]='12:14:26'}}''')
                link = vm.eval(b'methods.GetAchievementLink(character,123)')
                self.assertEqual(b'|cffffff00|Hachievement:123:ABC:1:12:14:26:4294967295:4294967295:4294967295:4294967295|h[Synthetic Achievement]|h|r', link)
                vm.execute(b'character.Achievements[123]="1:2"')
                self.assertEqual(b'|cffffff00|Hachievement:123:ABC:0:0:0:-1:0:0:0:0|h[Synthetic Achievement]|h|r', vm.eval(b'methods.GetAchievementLink(character,123)'))
                for case in ('no-guid', 'no-achievement', 'no-date'):
                    vm.execute(b"character={guid='ABC',Achievements={[123]=true},CompletionDates={[123]='12:14:26'}}")
                    vm.execute({'no-guid': b'character.guid=nil', 'no-achievement': b'character.Achievements[123]=nil', 'no-date': b'character.CompletionDates[123]=nil'}[case])
                    self.assertIsNone(vm.eval(b'methods.GetAchievementLink(character,123)'))


if __name__ == '__main__': unittest.main()
