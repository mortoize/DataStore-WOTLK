# DataStore_Quests

Quest log and completion observations.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Quests/. Existing module methods and character keys are preserved.

Public method names found in the module: `GetQuestHistory`, `GetQuestHistoryInfo`, `GetQuestInfo`, `GetQuestLogInfo`, `GetQuestLogNumRewards`, `GetQuestLogRewardInfo`, `GetQuestLogSize`, `HistoryBuild`, `HistoryLastUpdate`, `IsQuestCompletedBy`, `OnDisable`, `OnEnable`, `OnInitialize`, `QueryQuestHistory`, `SetupOptions`.
