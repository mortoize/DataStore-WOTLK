"""Registered actual DataStore callback: bounded opt-in numeric observations."""
import os
from pathlib import Path
import unittest
import zipfile
from lupa.lua51 import LuaRuntime

REPO=Path(__file__).resolve().parents[1]


def source(member):
    archive=os.environ.get('DATASTORE_TEST_ARCHIVE')
    if archive:
        with zipfile.ZipFile(archive)as package:
            return package.read(member).decode('utf-8-sig')
    return(REPO/'Source'/member).read_text(encoding='utf-8-sig')

def core_source():return source('DataStore/DataStore.lua')


def fixture(monitor=True, initialized=False, containers=False):
    vm=LuaRuntime(unpack_returned_tuples=True)
    vm.execute('''Rows={};Count=0;Reads=0;CountReads=0;Messages={};Fail=false;Clock=0
      gsub=string.gsub;format=string.format
      ERR_FRIEND_OFFLINE_S='%s has gone offline.'
      function wipe(t)for k in pairs(t)do t[k]=nil end end
      Frames={};Now=0;Modules={};Sent={}
      function GetTime()return Now end
      function CreateFrame()
        local f={scripts={},shown=true}
        function f:SetScript(k,v)self.scripts[k]=v end
        function f:Show()self.shown=true end;function f:Hide()self.shown=false end
        Frames[#Frames+1]=f;return f
      end
      function Tick(delta)
        Now=Now+delta
        for _,f in ipairs(Frames)do if f.shown and f.scripts.OnUpdate then f.scripts.OnUpdate(f,delta)end end
      end
      function UnitName()return 'Self'end;function GetRealmName()return 'Realm'end
      Guilded=true
      function IsInGuild()return Guilded end;function GetGuildInfo()return GuildName end
      function UnitFactionGroup()return 'Alliance'end
      strlen=string.len
      function strsplit(sep,s)
        local out={};local pos=1
        while true do local a,b=string.find(s,sep,pos,true)
          if not a then out[#out+1]=s:sub(pos);break end
          out[#out+1]=s:sub(pos,a-1);pos=b+1 end
        return unpack(out)
      end
      function GetNumGuildMembers(all)assert(all==true);CountReads=CountReads+1;return Count end
      function GetGuildRosterInfo(i)
        Reads=Reads+1;Clock=Clock+.1
        if Fail then error('synthetic native read failure')end
        if DuringRead then local f=DuringRead;DuringRead=nil;f()end
        local r=Rows[i];if r then return r.name,'Raider',1,80,'Mage',nil,'public',nil,r.online,nil,'MAGE'end
      end
      function fill(n)Count=n;Rows={};for i=1,n do Rows[i]={name='Member'..i,online=true}end end
      local ace={NewAddon=function(_,name)
        local a={events={},comms={},messages={},name=name};Modules[name]=a
        function a:RegisterEvent(event,callback)self.events[event]=callback end
        function a:UnregisterEvent(event)self.events[event]=nil end
        function a:RegisterComm(prefix,callback)self.comms[prefix]=callback end
        function a:RegisterMessage(kind,callback)self.messages[kind]=callback end
        function a:SendMessage(kind,...)
          Messages[#Messages+1]={kind,...}
          for _,m in pairs(Modules)do if m.messages[kind]then m.messages[kind](kind,...)end end
          if MessageHook then MessageHook(kind,...)end
        end
        function a:Serialize()return ''end
        function a:Deserialize(p)return true,p.kind,p.value end
        function a:SendCommMessage(...)Sent[#Sent+1]={...}end
        function a:SetupOptions()end
        return a
      end}
      local db={New=function()
        local function chars(t,k)local v={};rawset(t,k,v);return v end
        local function guilds(t,k)local v={Tabs={}};rawset(t,k,v);return v end
        return{global={Version=1,Characters=setmetatable({},{__index=chars}),Guilds=setmetatable({},{__index=guilds})}}
      end}
      function LibStub(name)
        if name=='AceAddon-3.0'then return ace end
        if name=='AceDB-3.0'then return db end
        if name=='LibBabble-Inventory-3.0'then return{GetLookupTable=function()return{}end}end
        error('unexpected library '..name)
      end
      function event()assert(type(DataStore.events.GUILD_ROSTER_UPDATE)=='function')
        return DataStore.events.GUILD_ROSTER_UPDATE('GUILD_ROSTER_UPDATE')end
    ''')
    if monitor:
        vm.execute('''M={running=true,trace={generation=1},samples={frames=0},begins=0,finishes=0}
          function M:Begin(name)
            assert(name=='DataStore.guild-roster');self.begins=self.begins+1
            if self.phaseCap then return end;return {at=Clock}
          end
          function M:Finish(token)self.finishes=self.finishes+1;self.lastMS=Clock-token.at end
          MortoizeStabilityMonitor=M
        ''')
    vm.execute(core_source())
    if initialized or containers:vm.execute('DataStore:OnInitialize()')
    if containers:
        vm.execute(source('DataStore_Containers/DataStore_Containers.lua'))
        vm.execute('DataStore_Containers:OnInitialize()')
    vm.execute('DataStore:OnEnable()')
    return vm


class GuildDiagnosticsTests(unittest.TestCase):
    def test_absent_or_disabled_monitor_preserves_native_reads_and_member_tuple(self):
        for mode in('absent','disabled'):
            with self.subTest(case=mode):
                vm=fixture(mode!='absent')
                if mode=='disabled':vm.execute('M.running=false')
                vm.execute('fill(3);event();Tick(.1);Online=DataStore:GetOnlineGuildMembers()')
                result=vm.eval("function()return DataStore:GetGuildMemberInfo('Member2')end")()
                self.assertEqual(('Member2','Raider',1,80,'Mage',None,'public',None,True,None,'MAGE'),result)
                self.assertEqual(4,vm.globals().Reads)
                self.assertEqual(1,vm.globals().CountReads)
                self.assertEqual({'Member1':True,'Member2':True,'Member3':True},dict(vm.globals().Online.items()))
                if mode=='disabled':
                    self.assertIsNone(vm.globals().M.trace.guildRosterReads)
                    self.assertEqual((0,0),(vm.globals().M.begins,vm.globals().M.finishes))

    def test_burst_counts_actual_scans_and_preserves_observed_offline_transitions(self):
        vm=fixture()
        vm.execute('fill(4);Rows[2]=nil;for i=1,1855 do event()end;Tick(.1)')
        probe=vm.globals().M.trace.guildRosterReads
        self.assertEqual(1,probe.schema)
        self.assertEqual('2026.12.08.3',probe.revision)
        self.assertEqual((1,2,1,1855),(probe.calls,probe.reads,probe.missing,probe.events))
        self.assertEqual({'frame':0,'calls':1,'reads':2,'missing':1,'events':1855,'failures':0},dict(probe.frames[1].items()))
        self.assertEqual((2,1),(vm.globals().Reads,vm.globals().CountReads))
        self.assertIsNone(vm.eval("DataStore:GetGuildMemberInfo('Member2')"))
        vm.execute('''Rows[2]={name='Member2',online=true};Tick(.1)
          Messages={};Rows[1].online=false;event();assert(DataStore:IsGuildMemberOnline('Member1')==false)
          Rows[1].online=true;event();assert(DataStore:IsGuildMemberOnline('Member1')==true)
          Rows[1].online=false;event();assert(DataStore:IsGuildMemberOnline('Member1')==false)''')
        self.assertEqual([('DATASTORE_GUILD_MEMBER_OFFLINE','Member1')]*2,
                         [(vm.globals().Messages[i][1],vm.globals().Messages[i][2])
                          for i in range(1,len(vm.globals().Messages)+1)
                          if vm.globals().Messages[i][1]=='DATASTORE_GUILD_MEMBER_OFFLINE'])
        self.assertEqual(False,vm.eval("DataStore:IsGuildMemberOnline('Member1')"))

    def test_empty_roster_frame_boundaries_and_full_phase_table_keep_bounded_buckets(self):
        vm=fixture()
        vm.execute('fill(0);event();Tick(.1);M.samples.frames=7;fill(2);M.phaseCap=true;event();Tick(.1);M.samples.frames=8;event();Tick(.1)')
        probe=vm.globals().M.trace.guildRosterReads
        self.assertEqual((2,2,0),(probe.calls,probe.reads,probe.missing))
        self.assertEqual({1,8},set(probe.frames.keys()))
        self.assertEqual({'frame':0,'calls':1,'reads':0,'missing':0,'events':1,'failures':0},dict(probe.frames[1].items()))
        self.assertEqual({'frame':7,'calls':1,'reads':2,'missing':0,'events':1,'failures':0},dict(probe.frames[8].items()))
        self.assertEqual((4,3),(vm.globals().Reads,vm.globals().CountReads))
        self.assertEqual((2,1),(vm.globals().M.begins,vm.globals().M.finishes))
        self.assertEqual({'schema','revision','calls','reads','missing','frames','events','failures'},set(probe.keys()))

    def test_capture_stop_or_replacement_rejects_stale_callback_observations(self):
        for mode in('stop','replace'):
            with self.subTest(case=mode):
                vm=fixture()
                vm.execute('fill(3);Old=M.trace')
                vm.execute('DuringRead=function()M.running=false end'if mode=='stop'else
                           'DuringRead=function()M.trace={generation=2}end')
                vm.execute('event();Tick(.1)')
                self.assertEqual({'frame':0,'calls':0,'reads':0,'missing':0,'events':1,'failures':0},
                                 dict(vm.globals().Old.guildRosterReads.frames[1].items()))
                if mode=='replace':self.assertIsNone(vm.globals().M.trace.guildRosterReads)
                else:self.assertEqual(0,vm.globals().M.trace.guildRosterReads.calls)
                self.assertEqual((1,0),(vm.globals().M.begins,vm.globals().M.finishes))
                self.assertEqual({'Member1':True,'Member2':True,'Member3':True},
                                 dict(vm.eval('DataStore:GetOnlineGuildMembers()').items()))
                vm.execute('M.running=true;M.samples.frames=1;event();Tick(.1)')
                self.assertEqual(3,vm.globals().M.trace.guildRosterReads.reads)
                self.assertEqual(6,vm.globals().Reads)

    def test_native_error_propagates_and_only_complete_recovery_is_recorded(self):
        vm=fixture()
        vm.execute('fill(3);Fail=true;event();Ok,Err=pcall(function()Tick(.1)end)')
        self.assertFalse(vm.globals().Ok)
        self.assertTrue(vm.globals().Err.endswith('synthetic native read failure'))
        self.assertEqual(0,vm.globals().M.trace.guildRosterReads.calls)
        self.assertEqual(1,vm.globals().M.trace.guildRosterReads.failures)
        self.assertEqual((1,0),(vm.globals().M.begins,vm.globals().M.finishes))
        vm.execute('Fail=false;Tick(.25)')
        probe=vm.globals().M.trace.guildRosterReads
        self.assertEqual((1,3,0),(probe.calls,probe.reads,probe.missing))
        self.assertEqual((4,2),(vm.globals().Reads,vm.globals().CountReads))
        self.assertEqual(1,vm.globals().M.finishes)


if __name__=='__main__':unittest.main()
