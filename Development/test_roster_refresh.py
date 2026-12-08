"""Actual registered core and Containers callbacks: bounded work and cache freshness."""
import unittest
from test_guild_diagnostics import fixture

def suppliers(v):return v.eval('DataStore:GetGuildBankTabSuppliers()')
def reply(v,stamp):
    v.execute("DataStore:GetGuildCommHandler()('DS_Cont',{kind=2,value='1:Tab:"+str(stamp)+":12:34'},'WHISPER','Member1')")

class RosterRefreshTests(unittest.TestCase):
    def test_native_sized_burst_runs_one_fixed_deadline_scan(self):
        v=fixture();v.execute('fill(559);for i=1,1680 do event()end')
        self.assertEqual((0,0),(v.globals().Reads,v.globals().CountReads))
        v.execute('Tick(.099)');self.assertEqual(0,v.globals().Reads)
        v.execute('event();Tick(.002)')
        p=v.globals().M.trace.guildRosterReads
        self.assertEqual((1,559,1681),(p.calls,p.reads,p.events))
        self.assertEqual((559,1),(v.globals().Reads,v.globals().CountReads))
        self.assertEqual(1,len(v.globals().Frames))
        self.assertFalse(v.globals().Frames[1].shown)
        v.execute('Tick(30)');self.assertEqual(1,v.globals().CountReads)
        v.execute('event();Tick(30)');self.assertEqual(2,v.globals().CountReads)

    def test_all_member_readers_refresh_dirty_snapshot_before_use(self):
        calls=["DataStore:GetGuildMemberInfo('Member1')","DataStore:GetGuildMemberAlts('Member1')",
               'DataStore:GetOnlineGuildMembers()',"DataStore:IsGuildMemberOnline('Member1')","DataStore:GetNameOfMain('Member1')"]
        for expression in calls:
            with self.subTest(reader=expression):
                v=fixture();v.execute('fill(2);event();Tick(.1);Rows[1].online=false;event()')
                result=v.eval(expression)
                self.assertEqual(2,v.globals().CountReads)
                if 'GetGuildMemberInfo'in expression:self.assertFalse(result[8])
                elif 'GetOnlineGuildMembers'in expression:self.assertFalse(result['Member1'])
                else:self.assertFalse(result)

    def test_detail_lookup_checks_identity_and_recovers_reordered_index(self):
        v=fixture();v.execute('fill(2);event();Tick(.1);Rows[1],Rows[2]=Rows[2],Rows[1];event()')
        row=v.eval("DataStore:GetGuildMemberInfo('Member1')")
        self.assertEqual(('Member1','Raider',1,80,'Mage',None,'public',None,True,None,'MAGE'),row)
        self.assertEqual((5,2),(v.globals().Reads,v.globals().CountReads))
        v.execute('Rows[1],Rows[2]=Rows[2],Rows[1]')
        self.assertIsNone(v.eval("DataStore:GetGuildMemberInfo('Member1')"))
        self.assertEqual('Member1',v.eval("DataStore:GetGuildMemberInfo('Member1')")[0])
        self.assertEqual((9,3),(v.globals().Reads,v.globals().CountReads))
        self.assertIsNone(v.eval("DataStore:GetGuildMemberInfo('Nobody')"))
        self.assertEqual(9,v.globals().Reads)

    def test_detail_native_error_identity_and_recovery_keep_single_row_query(self):
        v=fixture();v.execute('''fill(2);event();Tick(.1);Original=GetGuildRosterInfo;Bomb={point=true}
          GetGuildRosterInfo=function()Reads=Reads+1;error(Bomb,0)end
          Ok,Err=pcall(function()DataStore:GetGuildMemberInfo('Member1')end);assert(Err==Bomb)
          GetGuildRosterInfo=Original''')
        self.assertFalse(v.globals().Ok)
        self.assertEqual('Member1',v.eval("DataStore:GetGuildMemberInfo('Member1')")[0])
        self.assertEqual((4,1),(v.globals().Reads,v.globals().CountReads))

    def test_online_table_identity_and_self_shortcut_survive_refresh(self):
        v=fixture();v.execute('fill(2);event();Tick(.1);Held=DataStore:GetOnlineGuildMembers();Rows[1].online=false;event()')
        v.execute('assert(Held==DataStore:GetOnlineGuildMembers())')
        self.assertFalse(v.globals().Held.Member1)
        v.execute("GetNumGuildMembers=function()error('self queried roster')end;GetGuildRosterInfo=GetNumGuildMembers;event()")
        self.assertTrue(v.eval("DataStore:IsGuildMemberOnline('Self')"))

    def test_system_offline_message_clears_bank_and_alt_state_without_roster_poll(self):
        v=fixture(containers=True);v.execute('fill(2);event();Tick(.1)');reply(v,123)
        v.execute("DataStore:GetGuildCommHandler()('DataStore',{kind=1,value='AltOne'},'GUILD','Member1')")
        self.assertEqual('AltOne',v.eval("DataStore:GetGuildMemberAlts('Member1')"))
        before=v.globals().Reads
        v.execute("DataStore.events.CHAT_MSG_SYSTEM('CHAT_MSG_SYSTEM','Member1 has gone offline.')")
        self.assertIsNone(v.eval("DataStore:IsGuildMemberOnline('Member1')"))
        self.assertIsNone(v.eval("DataStore:GetGuildMemberAlts('Member1')"))
        self.assertIsNone(v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        self.assertEqual(before,v.globals().Reads)

    def test_bank_cache_invalidates_before_refresh_and_between_comm_writes(self):
        v=fixture(containers=True);v.execute('fill(3);event();Tick(.1);HeldSuppliers=DataStore:GetGuildBankTabSuppliers()')
        reply(v,123)
        self.assertEqual((123,12,34),v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        v.execute('Rows[1].online=false;event()')
        self.assertIsNone(v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        self.assertEqual(2,v.globals().CountReads)
        v.execute('Rows[1].online=true;event()');reply(v,124)
        self.assertEqual((124,12,34),v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        v.execute('Rows[1].online=false;event()')
        self.assertIsNone(v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        v.execute('Tick(.1);assert(HeldSuppliers==DataStore:GetGuildBankTabSuppliers())')
        self.assertEqual({},dict(suppliers(v).items()))
        self.assertFalse(v.eval("DataStore:IsGuildMemberOnline('Member1')"))

    def test_valid_online_bank_suppliers_survive_unrelated_guild_burst(self):
        v=fixture(containers=True);v.execute('fill(2);event();Tick(.1)');reply(v,123)
        v.execute("DataStore:GetGuildCommHandler()('DS_Cont',{kind=2,value='1:Tab:456:12:34'},'WHISPER','Member2')")
        v.execute('Held=DataStore:GetGuildBankTabSuppliers();Rows[2].online=false;event()')
        self.assertEqual({},dict(v.globals().Held.items()))
        self.assertEqual((123,12,34),v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        self.assertIsNone(v.eval("DataStore:GetGuildMemberBankTabInfo('Member2','Tab')"))
        self.assertEqual({'Member1'},set(suppliers(v).keys()))
        self.assertTrue(v.eval('Held==DataStore:GetGuildBankTabSuppliers()'))

    def test_member_status_reports_fresh_online_offline_absent_and_pending(self):
        v=fixture();v.execute('fill(2);Rows[2]=nil;event()')
        self.assertEqual((None,None,False),v.eval("DataStore:GetGuildMemberStatus('Member1')"))

        self.assertFalse(v.eval('DataStore:IsGuildRosterReady()'))
        self.assertEqual((2,1),(v.globals().Reads,v.globals().CountReads))
        v.execute("Rows[2]={name='Member2',online=false};Tick(.1)")
        self.assertEqual((True,True,True),v.eval("DataStore:GetGuildMemberStatus('Member1')"))
        self.assertEqual((True,False,True),v.eval("DataStore:GetGuildMemberStatus('Member2')"))
        self.assertEqual((False,None,True),v.eval("DataStore:GetGuildMemberStatus('Absent')"))
        self.assertEqual((4,2),(v.globals().Reads,v.globals().CountReads))
        v.execute('DataStore:OnDisable()')
        self.assertEqual((None,None,False),v.eval("DataStore:GetGuildMemberStatus('Member1')"))

    def test_missing_first_row_stops_after_one_native_read_until_retry(self):
        v=fixture();v.execute('fill(559);Rows[1]=nil;for i=1,1121 do event()end;Tick(.1)')
        self.assertEqual((1,1),(v.globals().Reads,v.globals().CountReads))
        p=v.globals().M.trace.guildRosterReads
        self.assertEqual((1,1,1,1121),(p.calls,p.reads,p.missing,p.events))
        v.execute("for i=1,1000 do assert(DataStore:GetGuildMemberInfo('Member559')==nil)end")
        self.assertEqual(1,v.globals().Reads)
        v.execute("Rows[1]={name='Member1',online=true};Tick(.1)")
        self.assertEqual((560,2),(v.globals().Reads,v.globals().CountReads))
        self.assertEqual((2,560,1),(p.calls,p.reads,p.missing))
        self.assertTrue(v.eval('DataStore:IsGuildRosterReady()'))

    def test_missing_interior_row_never_exposes_partial_detail_index(self):
        v=fixture();v.execute('fill(559);Rows[279]=nil;event();Tick(.1)')
        self.assertEqual((279,1),(v.globals().Reads,v.globals().CountReads))
        self.assertIsNone(v.eval("DataStore:GetGuildMemberInfo('Member278')"))
        self.assertEqual((None,None,False),v.eval("DataStore:GetGuildMemberStatus('Member278')"))
        self.assertEqual(279,v.globals().Reads)
        v.execute("Rows[279]={name='Member279',online=true};Tick(.1)")
        self.assertEqual('Member278',v.eval("DataStore:GetGuildMemberInfo('Member278')")[0])
        self.assertEqual((839,2),(v.globals().Reads,v.globals().CountReads))
    def test_pending_supplier_data_reappears_without_new_network_request(self):
        v=fixture(containers=True);v.execute('fill(2);event();Tick(.1)');reply(v,123)
        v.execute('SentBefore=#Sent;Rows[2]=nil;event()')
        self.assertIsNone(v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        self.assertEqual({},dict(suppliers(v).items()))
        v.execute("Rows[2]={name='Member2',online=true};Tick(.1)")
        self.assertEqual((123,12,34),v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        self.assertEqual(v.globals().SentBefore,len(v.globals().Sent))

    def test_bank_view_notifications_do_not_turn_burst_into_immediate_scans(self):
        v=fixture(containers=True);v.execute('fill(2);event();Tick(.1)');reply(v,123)
        v.execute('''UIUpdates=0;MessageHook=function(kind)
          if kind=='DATASTORE_GUILD_BANKTABS_UPDATED'then UIUpdates=UIUpdates+1;DataStore:GetGuildBankTabSuppliers()end end
          for i=1,1680 do event()end''')
        self.assertEqual((2,1,0),(v.globals().Reads,v.globals().CountReads,v.globals().UIUpdates))
        v.execute('Tick(.1)')
        self.assertEqual((4,2,1),(v.globals().Reads,v.globals().CountReads,v.globals().UIUpdates))
        self.assertEqual((123,12,34),v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))

    def test_comm_during_error_backoff_keeps_reply_quarantined_until_fresh_roster(self):
        v=fixture(containers=True);v.execute('fill(2);event();Tick(.1)');reply(v,100)
        v.execute('Fail=true;event();Ok=pcall(function()Tick(.1)end)')
        self.assertFalse(v.globals().Ok)
        self.assertEqual({},dict(suppliers(v).items()))
        v.execute('Fail=false');reply(v,200)
        self.assertIsNone(v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        v.execute('event()')
        self.assertEqual({},dict(suppliers(v).items()))
        reply(v,300);v.execute('Tick(.25)')
        self.assertEqual((300,12,34),v.eval("DataStore:GetGuildMemberBankTabInfo('Member1','Tab')"))
        self.assertEqual({'Member1'},set(suppliers(v).keys()))
        self.assertEqual(3,v.globals().CountReads)

    def test_disabled_or_changed_scope_drops_late_comm_before_cache_write(self):
        for mode in ('disabled','scope'):
            with self.subTest(mode=mode):
                v=fixture(containers=True)
                v.execute("GuildName='First';DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE');fill(2);Tick(.1)")
                reply(v,123)
                if mode=='disabled':v.execute('DataStore:OnDisable()')
                else:
                    v.execute("""event();DuringRead=function()
                      GuildName='Second';fill(2);Rows[1].name='New1';Rows[2].name='New2'
                      DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE')end""")
                reply(v,456)
                self.assertEqual({},dict(suppliers(v).items()))

    def test_native_error_identity_and_retry_backoff_are_bounded(self):
        v=fixture();v.execute('''fill(3);Original=GetGuildRosterInfo;Bomb={reason='native'}
          GetGuildRosterInfo=function()Reads=Reads+1;error(Bomb,0)end
          event();Ok,Err=pcall(function()Tick(.1)end);assert(Err==Bomb)
          for i=1,1500 do event();assert(DataStore:GetGuildMemberInfo('Member1')==nil)end''')
        self.assertFalse(v.globals().Ok)
        self.assertEqual((1,1),(v.globals().Reads,v.globals().CountReads))
        v.execute('GetGuildRosterInfo=Original;Tick(.249)');self.assertEqual(1,v.globals().Reads)
        v.execute('Tick(.002)')
        self.assertEqual((4,2),(v.globals().Reads,v.globals().CountReads))
        self.assertEqual((1,1),(v.globals().M.trace.guildRosterReads.calls,v.globals().M.trace.guildRosterReads.failures))

    def test_reentrant_notification_retains_one_followup_without_catchup(self):
        v=fixture();v.execute('fill(3);DuringRead=function()Rows[3].online=false;event()end;event();Tick(.1)')
        self.assertEqual(1,v.globals().CountReads)
        self.assertTrue(v.globals().Frames[1].shown)
        v.execute('Tick(.1);Tick(100)')
        self.assertEqual((6,2),(v.globals().Reads,v.globals().CountReads))
        self.assertFalse(v.globals().Frames[1].shown)
        self.assertFalse(v.eval("DataStore:IsGuildMemberOnline('Member3')"))

    def test_disable_during_native_read_rejects_stale_rows_and_reuses_worker(self):
        v=fixture();v.execute('fill(3);DuringRead=function()DataStore:OnDisable()end;event();Tick(.1)')
        self.assertEqual({},dict(v.eval('DataStore:GetOnlineGuildMembers()').items()))
        self.assertIsNone(v.eval("DataStore:GetGuildMemberInfo('Member1')"))
        self.assertFalse(v.globals().Frames[1].shown)
        self.assertEqual((1,1),(v.globals().Reads,v.globals().CountReads))
        v.execute("fill(1);Rows[1].name='New';DataStore:OnEnable()")
        self.assertEqual('New',v.eval("DataStore:GetGuildMemberInfo('New')")[0])
        self.assertEqual(1,len(v.globals().Frames))

    def test_guild_change_during_read_rejects_old_scope_and_refreshes_new_scope(self):
        v=fixture(initialized=True);v.execute('''GuildName='First';DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE');fill(2)
          DuringRead=function()GuildName='Second';fill(2);Rows[1].name='New1';Rows[2].name='New2'
            DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE')end
          event();Tick(.1)''')
        self.assertEqual(1,v.globals().Reads)
        v.execute('Tick(.1)')
        self.assertIsNone(v.eval("DataStore:GetGuildMemberInfo('Member1')"))
        self.assertEqual({'New1':True,'New2':True},dict(v.eval('DataStore:GetOnlineGuildMembers()').items()))
        self.assertEqual('Second',v.eval("DataStore.db.global.Characters['Default.Realm.Self'].guildName"))

    def test_disable_in_offline_consumer_cannot_repopulate_cleared_state(self):
        v=fixture();v.execute('''fill(1);event();Tick(.1);Rows[1].online=false;event()
          MessageHook=function(kind)if kind=='DATASTORE_GUILD_MEMBER_OFFLINE'then DataStore:OnDisable()end end
          Tick(.1)''')
        self.assertEqual({},dict(v.eval('DataStore:GetOnlineGuildMembers()').items()))
        self.assertFalse(v.globals().Frames[1].shown)

    def test_transient_nil_guild_name_and_confirmed_leave_have_distinct_cleanup(self):
        v=fixture(initialized=True);v.execute("GuildName='First';DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE');fill(2);Tick(.1)")
        v.execute("GuildName=nil;DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE')")
        self.assertEqual('Member1',v.eval("DataStore:GetGuildMemberInfo('Member1')")[0])
        self.assertEqual('First',v.eval("DataStore.db.global.Characters['Default.Realm.Self'].guildName"))
        before=v.globals().CountReads
        v.execute("Guilded=false;DataStore.events.PLAYER_GUILD_UPDATE('PLAYER_GUILD_UPDATE');Tick(10)")
        self.assertEqual(before,v.globals().CountReads)
        self.assertEqual({},dict(v.eval('DataStore:GetOnlineGuildMembers()').items()))
        self.assertIsNone(v.eval("DataStore.db.global.Characters['Default.Realm.Self'].guildName"))
        self.assertIsNone(v.globals().DataStore.events.GUILD_ROSTER_UPDATE)

if __name__=='__main__':unittest.main(verbosity=2)
