"""Actual DataStore callbacks: unit isolation, fixed coalescing, incremental scans."""
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def source(rel):return(ROOT/'Source'/rel).read_text('utf-8-sig')
from lupa.lua51 import LuaRuntime
def env(*names):
    l=LuaRuntime(unpack_returned_tuples=True)
    l.execute('''DataStore={};floor=math.floor;ceil=math.ceil;min=math.min;format=string.format
      strsub=string.sub;MAX_ARENA_TEAMS=3;Now=0;Clock=0;Combat=false;Frames={};Calls={}
      function wipe(t)for k in pairs(t)do t[k]=nil end;return t end
      function time()return 100 end;function UnitGUID()return '0xABC'end
      function UnitIsUnit(a,b)return a=='selfalias' and b=='player'end
      function InCombatLockdown()return Combat end
      function debugprofilestop()Clock=Clock+.05;return Clock end
      function CreateFrame()local f={scripts={},shown=true};Frames[#Frames+1]=f
       function f:Show()self.shown=true end;function f:Hide()self.shown=false end
       function f:IsShown()return self.shown end;function f:SetScript(k,v)self.scripts[k]=v end;return f end
      function tick(dt)for _,f in ipairs(Frames)do if f.shown and f.scripts.OnUpdate then f.scripts.OnUpdate(f,dt or .05)end end end
      Libs={};Libs['AceAddon-3.0']={NewAddon=function(_,name)
       local a={events={},messages={},ThisCharacter={Stats={},Inventory={},Achievements={},CompletionDates={}},db={global={Options={AutoClearGuildInventory=0}}}}
       function a:RegisterEvent(e,f)self.events[e]=f or e end;function a:UnregisterEvent(e)self.events[e]=nil end
       function a:SetupOptions()end;function a:SendMessage(m,d)self.messages[#self.messages+1]=d end
       return a end};Libs['AceLocale-3.0']={GetLocale=function()return {}end}
      function LibStub(n)return assert(Libs[n],n)end
      function event(a,e,u)local f=a.events[e];if type(f)=='string'then return a[f](a,e,u)else return f(e,u)end end
      function counted(n,...)
       Calls[n]=(Calls[n]or 0)+1
       if n=='GetArenaTeam'then return end
       if n=='GetInventoryItemLink'then if Empty then return end;return 'item:123:0:0:0:0:0:0:0'end
       if n=='GetItemInfo'then if Missing then return end;return 'fixture',nil,4,251 end
       return 1,2,3,4,5,6,7,8
      end''')
    for api in '''UnitHealthMax UnitPowerType UnitPowerMax UnitResistance UnitStat UnitArmor UnitDamage UnitAttackSpeed
      UnitAttackPower GetCombatRating GetCritChance GetExpertise UnitRangedDamage UnitRangedAttackPower GetRangedCritChance
      GetSpellBonusDamage GetSpellBonusHealing GetSpellCritChance GetManaRegen UnitDefense GetDodgeChance GetParryChance
      GetBlockChance GetPVPLifetimeStats GetArenaCurrency GetHonorCurrency GetArenaTeam GetInventoryItemLink GetItemInfo'''.split():
        l.execute(f'{api}=function(...)return counted("{api}",...)end')
    for name in names:
        s=source(f'DataStore_{name}/DataStore_{name}.lua')
        if name=='Inventory':s=s[:s.index('local PT = LibStub(')]
        l.execute(s);l.execute(f'DataStore_{name}:OnEnable()')
    return l
class DataStoreEvents(unittest.TestCase):
    def test_foreign_events_do_no_native_reads_and_self_bursts_coalesce(self):
        l=env('Stats','Inventory');l.execute('''for _,a in ipairs({DataStore_Stats,DataStore_Inventory})do
          for n=1,100 do event(a,'UNIT_INVENTORY_CHANGED','raid7');event(a,'UNIT_INVENTORY_CHANGED','target')end
          end;tick(.2);assert(next(Calls)==nil)
          for n=1,100 do event(DataStore_Stats,'UNIT_INVENTORY_CHANGED','player');event(DataStore_Inventory,'UNIT_INVENTORY_CHANGED','selfalias')end
          tick(.09);assert(next(Calls)==nil);tick(.011)
          assert(Calls.GetInventoryItemLink==19 and Calls.UnitHealthMax==1)
          assert(#DataStore_Stats.messages==1 and #DataStore_Inventory.messages==1)
          tick(1);assert(Calls.GetInventoryItemLink==19)''')
    def test_empty_and_uncached_equipment_are_distinct_and_retry_after_cache_ready(self):
        l=env('Inventory')
        s=source('DataStore_Inventory/DataStore_Inventory.lua')
        l.globals().AverageItemLevel=l.execute(s[s.index('local function _GetAverageItemLevel('):s.index('local sentRequests')]+ '\nreturn _GetAverageItemLevel')
        l.execute('''local a=DataStore_Inventory;Empty=true;event(a,'PLAYER_ALIVE')
          assert(a.ThisCharacter.averageItemLvl==0 and not a.ThisCharacter.itemInfoPending)
          Empty=false;Missing=true;event(a,'UNIT_INVENTORY_CHANGED','player');tick(.1)
          assert(a.ThisCharacter.averageItemLvl==nil and a.ThisCharacter.itemInfoPending)
          setmetatable(a.ThisCharacter,{__index={averageItemLvl=0}})
          assert(AverageItemLevel(a.ThisCharacter)==nil,'AceDB default must not turn pending into a valid zero')
          assert(a.ThisCharacter.Inventory[1]==123)
          Missing=false;event(a,'GET_ITEM_INFO_RECEIVED',123);tick(.1)
          assert(a.ThisCharacter.averageItemLvl==251 and AverageItemLevel(a.ThisCharacter)==251 and not a.ThisCharacter.itemInfoPending)''')
    def test_disable_cancels_pending_work_and_alive_still_initializes(self):
        l=env('Stats','Inventory');l.execute('''for _,a in ipairs({DataStore_Stats,DataStore_Inventory})do
          event(a,'UNIT_INVENTORY_CHANGED','player');a:OnDisable()end
          tick(1);assert(next(Calls)==nil)
          for _,a in ipairs({DataStore_Stats,DataStore_Inventory})do a:OnEnable();event(a,'PLAYER_ALIVE')end
          assert(Calls.UnitHealthMax==1 and Calls.GetInventoryItemLink==19)''')
class AchievementScan(unittest.TestCase):
    def test_incomplete_criteria_abort_without_publishing_a_partial_catalogue(self):
        l=self.fixture();l.execute('''local old=A.ThisCharacter.Achievements
          A.ThisCharacter.lastUpdate=55
          function GetAchievementCriteriaInfo()return nil end
          event(A,'PLAYER_ALIVE');tick(.016)
          assert(not A.MortoizePerformance.running and A.ThisCharacter.Achievements==old)
          assert(A.ThisCharacter.lastUpdate==55 and #A.messages==0)''')
    def fixture(self):
        l=env('Achievements');l.execute('''A=DataStore_Achievements;A.ThisCharacter.Achievements[999]=true
          function GetCategoryList()return {1,2}end
          function GetCategoryNumAchievements()return 50 end
          function GetAchievementInfo(a,b)local id=b or a;return id,'Name',1,Earned and id==2,1,2,9 end
          function GetAchievementNumCriteria()return 20 end
          function GetAchievementCriteriaInfo(id,j)Calls.criteria=(Calls.criteria or 0)+1;return 'C',1,false,j,20 end
          function GetPreviousAchievement(id)if id==1 then return 2 elseif id==2 then return 1 end end
          function GetNumCompletedAchievements()return 50,1 end;function GetTotalAchievementPoints()return 10 end
          function finish()for n=1,2000 do if not A.MortoizePerformance.running then return end;tick(.016)end;error('scan stuck')end
        ''');return l
    def test_initial_scan_is_bounded_deduplicated_and_atomically_published(self):
        l=self.fixture();l.execute('''event(A,'PLAYER_ALIVE');assert(Calls.criteria==nil and A.ThisCharacter.Achievements[999])
          tick(.016);assert(Calls.criteria>0 and Calls.criteria<1000 and A.ThisCharacter.Achievements[999])
          finish();assert(Calls.criteria==1000 and not A.ThisCharacter.Achievements[999])
          assert(A.ThisCharacter.Achievements[1] and A.ThisCharacter.Achievements[50])
          assert(#A.messages==1 and A.messages[1]=='Achievements' and A.MortoizePerformance.maxMS<2)''')
    def test_earned_event_wins_over_draft_and_combat_pauses_optional_scan(self):
        l=self.fixture();l.execute('''event(A,'PLAYER_ALIVE');tick(.016);Earned=true
          event(A,'ACHIEVEMENT_EARNED',2);assert(A.ThisCharacter.Achievements[2]==true)
          local calls=Calls.criteria;Combat=true;for n=1,100 do tick(.016)end;assert(Calls.criteria==calls)
          Combat=false;finish();assert(A.ThisCharacter.Achievements[2]==true and A.ThisCharacter.CompletionDates[2]=='1:2:9')''')
    def test_restart_and_disable_cannot_commit_a_stale_scan(self):
        l=self.fixture();l.execute('''event(A,'PLAYER_ALIVE');tick(.016);event(A,'PLAYER_ALIVE');finish()
          assert(#A.messages==1);event(A,'PLAYER_ALIVE');tick(.016);A:OnDisable();local calls=Calls.criteria
          tick(1);assert(Calls.criteria==calls and #A.messages==1 and not A.MortoizePerformance.running)''')
if __name__=='__main__':unittest.main()
