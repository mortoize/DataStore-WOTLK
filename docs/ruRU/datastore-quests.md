# DataStore_Quests

Запись квестов и наблюдения за завершением.

Позволяет этому провайдеру и войти в систему каждого персонажа, чтобы обновить свои наблюдения. При необходимости откройте соответствующее окно игры (банк, почтовый ящик, аукционный дом или профессию). Другие символы и закрытые окна могут предоставлять только кэшированные данные. Потребительский код должен проверять наличие поставщика и временные метки.

Ссылка на реализацию и API: Source/DataStore_Quests/. Сохранены существующие методы модулей и ключи символов.

Названия общедоступных методов, найденных в модуле: `GetQuestHistory`, `GetQuestHistoryInfo`, `GetQuestInfo`, `GetQuestLogInfo`, `GetQuestLogNumRewards`, `GetQuestLogRewardInfo`, `GetQuestLogSize`, `HistoryBuild`, `HistoryLastUpdate`, `IsQuestCompletedBy`, `OnDisable`, `OnEnable`, `OnInitialize`, `QueryQuestHistory`, `SetupOptions`.
