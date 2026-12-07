# DataStore

Clés de caractères partagées, enregistrement des modules et API en lecture seule pour les consommateurs.

Activez ce fournisseur et connectez-vous sur chaque caractère pour actualiser ses observations.  Ouvrez la fenêtre de jeu pertinente au besoin (banque, boîte aux lettres, maison d'enchères ou profession). D'autres caractères et fenêtres fermées ne peuvent fournir que des données en cache. Le code de consommation doit vérifier la disponibilité et les horodatages du fournisseur.

Mise en œuvre et référence API: Source/DataStore/. Les méthodes de module existantes et les touches de caractère sont conservées.

Noms de méthode publics trouvés dans le module: `AddOptionCategory`, `DBUpdaters`, `DeleteCharacter`, `DeleteRealm`, `GetAccounts`, `GetCharacter`, `GetCharacterTable`, `GetCharacters`, `GetDBVersion`, `GetGuild`, `GetGuildCommHandler`, `GetGuildMemberAlts`, `GetGuildMemberInfo`, `GetGuilds`, `GetModuleLastUpdate`, `GetModules`, `GetNameOfMain`, `GetNumCharactersInDB`, `GetOnlineGuildMembers`, `GetOption`, `GetRealms`, `ImportCharacter`, `ImportData`, `IsGuildMemberOnline`, `IsModuleEnabled`, `OnDisable`, `OnEnable`, `OnInitialize`, `OnUpdate`, `RegisterModule`, `SetCharacterBasedMethod`, `SetCheckBoxTooltip`, `SetDBVersion`, `SetGuildBasedMethod`, `SetGuildCommCallbacks`, `SetOption`, `SetupInfoPanel`, `SetupOptions`, `ToggleOption`, `UpdateMemoryUsage`, `UpdateMyMemoryUsage`.
