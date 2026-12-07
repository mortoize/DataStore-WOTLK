# DataStore

Claves de caracteres compartidos, registro de módulos y API de consumo solo lectura.

Permite a este proveedor y inicie sesión en cada personaje para refrescar sus observaciones. Abra la ventana de juego pertinente cuando sea necesario (banco, buzón, casa de subastas o profesión). Otros caracteres y ventanas cerradas sólo pueden proporcionar datos de caché. El código de consumo debe comprobar la disponibilidad del proveedor y los horarios.

Referencia de implementación y API: Source/DataStore/. Se conservan métodos de módulos existentes y claves de carácter.

Nombres de los métodos públicos encontrados en el módulo: `AddOptionCategory`, `DBUpdaters`, `DeleteCharacter`, `DeleteRealm`, `GetAccounts`, `GetCharacter`, `GetCharacterTable`, `GetCharacters`, `GetDBVersion`, `GetGuild`, `GetGuildCommHandler`, `GetGuildMemberAlts`, `GetGuildMemberInfo`, `GetGuilds`, `GetModuleLastUpdate`, `GetModules`, `GetNameOfMain`, `GetNumCharactersInDB`, `GetOnlineGuildMembers`, `GetOption`, `GetRealms`, `ImportCharacter`, `ImportData`, `IsGuildMemberOnline`, `IsModuleEnabled`, `OnDisable`, `OnEnable`, `OnInitialize`, `OnUpdate`, `RegisterModule`, `SetCharacterBasedMethod`, `SetCheckBoxTooltip`, `SetDBVersion`, `SetGuildBasedMethod`, `SetGuildCommCallbacks`, `SetOption`, `SetupInfoPanel`, `SetupOptions`, `ToggleOption`, `UpdateMemoryUsage`, `UpdateMyMemoryUsage`.
