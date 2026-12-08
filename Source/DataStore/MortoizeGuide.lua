-- Generated help index. Body strings are in the optional documentation addon.
local L=_G["DataStore-WOTLK_DocumentationLocale"]
L.guide={order={"installation","overview","datastore","datastore-achievements","datastore-auctions","datastore-characters","datastore-containers","datastore-crafts","datastore-currencies","datastore-inventory","datastore-mails","datastore-pets","datastore-quests","datastore-reputations","datastore-skills","datastore-spells","datastore-stats","datastore-talents","localization"},locales={}}
L.guideDataAddon="DataStore-WOTLK_Documentation"
L.guideState="not-ready"
function L:EnsureGuide()
 if self.guideDataReady then self.guideState="ready";return true end
 if self.guideState=="loading"or self.guideState=="error"then return false end
 if InCombatLockdown and InCombatLockdown()then return false end
 self.guideState="loading"
 local ok,reason
 if LoadAddOn then
  local success,value,err=pcall(LoadAddOn,self.guideDataAddon)
  ok=success and value;reason=success and err or value
 end
 if ok and self.guideDataReady then self.guideState="ready";self.guideError=nil;return true end
 self.guideState="error";self.guideError=tostring(reason or"MISSING");return false
end
local function page(code,id,title)
 return setmetatable({title=title},{__index=function(t,key)
  if key~="text"then return end
  if not L:EnsureGuide()then
   return (L.TextID and L:TextID("HELP")or"Help")..": "..L.guideDataAddon.." ("..tostring(L.guideError or"combat")..")"
  end
  local selected=L.guideBodies[code]or{}
  local value=selected[id]or(L.guideBodies.enUS or{})[id]or""
  rawset(t,"text",value);return value
 end})
end
L.guide.locales["enUS"]={
 ["installation"]=page("enUS","installation","Installation and updates"),
 ["overview"]=page("enUS","overview","Provider bundle and consumers"),
 ["datastore"]=page("enUS","datastore","DataStore"),
 ["datastore-achievements"]=page("enUS","datastore-achievements","DataStore_Achievements"),
 ["datastore-auctions"]=page("enUS","datastore-auctions","DataStore_Auctions"),
 ["datastore-characters"]=page("enUS","datastore-characters","DataStore_Characters"),
 ["datastore-containers"]=page("enUS","datastore-containers","DataStore_Containers"),
 ["datastore-crafts"]=page("enUS","datastore-crafts","DataStore_Crafts"),
 ["datastore-currencies"]=page("enUS","datastore-currencies","DataStore_Currencies"),
 ["datastore-inventory"]=page("enUS","datastore-inventory","DataStore_Inventory"),
 ["datastore-mails"]=page("enUS","datastore-mails","DataStore_Mails"),
 ["datastore-pets"]=page("enUS","datastore-pets","DataStore_Pets"),
 ["datastore-quests"]=page("enUS","datastore-quests","DataStore_Quests"),
 ["datastore-reputations"]=page("enUS","datastore-reputations","DataStore_Reputations"),
 ["datastore-skills"]=page("enUS","datastore-skills","DataStore_Skills"),
 ["datastore-spells"]=page("enUS","datastore-spells","DataStore_Spells"),
 ["datastore-stats"]=page("enUS","datastore-stats","DataStore_Stats"),
 ["datastore-talents"]=page("enUS","datastore-talents","DataStore_Talents"),
 ["localization"]=page("enUS","localization","Languages and the EC guide"),
}
L.guide.locales["huHU"]={
 ["installation"]=page("huHU","installation","Telepítés és frissítés"),
 ["overview"]=page("huHU","overview","Provider-csomag és fogyasztók"),
 ["datastore"]=page("huHU","datastore","DataStore"),
 ["datastore-achievements"]=page("huHU","datastore-achievements","DataStore _ eredmények"),
 ["datastore-auctions"]=page("huHU","datastore-auctions","DataStore _ aukciók"),
 ["datastore-characters"]=page("huHU","datastore-characters","DataStore _ Characters"),
 ["datastore-containers"]=page("huHU","datastore-containers","DataStore _ containers"),
 ["datastore-crafts"]=page("huHU","datastore-crafts","DataStore _ Craft"),
 ["datastore-currencies"]=page("huHU","datastore-currencies","DataStore _ Pénznemek"),
 ["datastore-inventory"]=page("huHU","datastore-inventory","DataStore _ Leltár"),
 ["datastore-mails"]=page("huHU","datastore-mails","DataStore _ Mails"),
 ["datastore-pets"]=page("huHU","datastore-pets","DataStore _ Pets"),
 ["datastore-quests"]=page("huHU","datastore-quests","DataStore _ küldetések"),
 ["datastore-reputations"]=page("huHU","datastore-reputations","DataStore _ Reputations"),
 ["datastore-skills"]=page("huHU","datastore-skills","DataStore _ Skills"),
 ["datastore-spells"]=page("huHU","datastore-spells","DataStore _ Spells"),
 ["datastore-stats"]=page("huHU","datastore-stats","DataStore _ Stats"),
 ["datastore-talents"]=page("huHU","datastore-talents","DataStore _ Talents"),
 ["localization"]=page("huHU","localization","Nyelvek és az EC súgó"),
}
L.guide.locales["deDE"]={
 ["installation"]=page("deDE","installation","Installation und Aktualisierungen"),
 ["overview"]=page("deDE","overview","Provider-Bundle und Verbraucher"),
 ["datastore"]=page("deDE","datastore","DataStore"),
 ["datastore-achievements"]=page("deDE","datastore-achievements","DataStore_Achieves"),
 ["datastore-auctions"]=page("deDE","datastore-auctions","DataStore_Auktionen"),
 ["datastore-characters"]=page("deDE","datastore-characters","DataStore_Charakter"),
 ["datastore-containers"]=page("deDE","datastore-containers","DataStore_Container"),
 ["datastore-crafts"]=page("deDE","datastore-crafts","DataStore_Crafts"),
 ["datastore-currencies"]=page("deDE","datastore-currencies","DataStore_Währungen"),
 ["datastore-inventory"]=page("deDE","datastore-inventory","DataStore_Inventar"),
 ["datastore-mails"]=page("deDE","datastore-mails","DataStore_Mails"),
 ["datastore-pets"]=page("deDE","datastore-pets","DataStore_Pets"),
 ["datastore-quests"]=page("deDE","datastore-quests","DataStore_Quest"),
 ["datastore-reputations"]=page("deDE","datastore-reputations","DataStore_Reputationen"),
 ["datastore-skills"]=page("deDE","datastore-skills","Datenspeicher_Skills"),
 ["datastore-spells"]=page("deDE","datastore-spells","Datenspeicher_Spells"),
 ["datastore-stats"]=page("deDE","datastore-stats","DataStore_Stats"),
 ["datastore-talents"]=page("deDE","datastore-talents","DataStore_Talents"),
 ["localization"]=page("deDE","localization","Sprachen und der EG-Leitfaden"),
}
L.guide.locales["frFR"]={
 ["installation"]=page("frFR","installation","Installation et mises à jour"),
 ["overview"]=page("frFR","overview","Groupe de fournisseurs et consommateurs"),
 ["datastore"]=page("frFR","datastore","DataStore"),
 ["datastore-achievements"]=page("frFR","datastore-achievements","Résultats de DataStore"),
 ["datastore-auctions"]=page("frFR","datastore-auctions","Fonctions de DataStore"),
 ["datastore-characters"]=page("frFR","datastore-characters","Caractéristiques de DataStore"),
 ["datastore-containers"]=page("frFR","datastore-containers","DataStore_Contients"),
 ["datastore-crafts"]=page("frFR","datastore-crafts","Arrangements de données"),
 ["datastore-currencies"]=page("frFR","datastore-currencies","Fonctions de données"),
 ["datastore-inventory"]=page("frFR","datastore-inventory","Inventaire des données"),
 ["datastore-mails"]=page("frFR","datastore-mails","DataStore_Mails"),
 ["datastore-pets"]=page("frFR","datastore-pets","Les _Animaux de données"),
 ["datastore-quests"]=page("frFR","datastore-quests","Quêtes_de_données"),
 ["datastore-reputations"]=page("frFR","datastore-reputations","Réputations de DataStore"),
 ["datastore-skills"]=page("frFR","datastore-skills","Compétences de DataStore"),
 ["datastore-spells"]=page("frFR","datastore-spells","Les_orthographes de données"),
 ["datastore-stats"]=page("frFR","datastore-stats","Statistiques"),
 ["datastore-talents"]=page("frFR","datastore-talents","Talents de données"),
 ["localization"]=page("frFR","localization","Les langues et le guide de la CE"),
}
L.guide.locales["esES"]={
 ["installation"]=page("esES","installation","Instalación y actualizaciones"),
 ["overview"]=page("esES","overview","Proveedor paquete y consumidores"),
 ["datastore"]=page("esES","datastore","DataStore"),
 ["datastore-achievements"]=page("esES","datastore-achievements","DataStore_ Logros"),
 ["datastore-auctions"]=page("esES","datastore-auctions","DataStore_Auctions"),
 ["datastore-characters"]=page("esES","datastore-characters","DataStore_Characters"),
 ["datastore-containers"]=page("esES","datastore-containers","DataStore_Containers"),
 ["datastore-crafts"]=page("esES","datastore-crafts","DataStore_Crafts"),
 ["datastore-currencies"]=page("esES","datastore-currencies","DataStore_Currencies"),
 ["datastore-inventory"]=page("esES","datastore-inventory","DataStore_Inventory"),
 ["datastore-mails"]=page("esES","datastore-mails","DataStore_Mails"),
 ["datastore-pets"]=page("esES","datastore-pets","DataStore_Pets"),
 ["datastore-quests"]=page("esES","datastore-quests","DataStore_Quests"),
 ["datastore-reputations"]=page("esES","datastore-reputations","DataStore_Reputations"),
 ["datastore-skills"]=page("esES","datastore-skills","DataStore_Skills"),
 ["datastore-spells"]=page("esES","datastore-spells","DataStore_Spells"),
 ["datastore-stats"]=page("esES","datastore-stats","DataStore_Stats"),
 ["datastore-talents"]=page("esES","datastore-talents","DataStore_Talents"),
 ["localization"]=page("esES","localization","Idiomas y guía de la CE"),
}
L.guide.locales["esMX"]={
 ["installation"]=page("esMX","installation","Instalación y actualizaciones"),
 ["overview"]=page("esMX","overview","Proveedor paquete y consumidores"),
 ["datastore"]=page("esMX","datastore","DataStore"),
 ["datastore-achievements"]=page("esMX","datastore-achievements","DataStore_ Logros"),
 ["datastore-auctions"]=page("esMX","datastore-auctions","DataStore_Auctions"),
 ["datastore-characters"]=page("esMX","datastore-characters","DataStore_Characters"),
 ["datastore-containers"]=page("esMX","datastore-containers","DataStore_Containers"),
 ["datastore-crafts"]=page("esMX","datastore-crafts","DataStore_Crafts"),
 ["datastore-currencies"]=page("esMX","datastore-currencies","DataStore_Currencies"),
 ["datastore-inventory"]=page("esMX","datastore-inventory","DataStore_Inventory"),
 ["datastore-mails"]=page("esMX","datastore-mails","DataStore_Mails"),
 ["datastore-pets"]=page("esMX","datastore-pets","DataStore_Pets"),
 ["datastore-quests"]=page("esMX","datastore-quests","DataStore_Quests"),
 ["datastore-reputations"]=page("esMX","datastore-reputations","DataStore_Reputations"),
 ["datastore-skills"]=page("esMX","datastore-skills","DataStore_Skills"),
 ["datastore-spells"]=page("esMX","datastore-spells","DataStore_Spells"),
 ["datastore-stats"]=page("esMX","datastore-stats","DataStore_Stats"),
 ["datastore-talents"]=page("esMX","datastore-talents","DataStore_Talents"),
 ["localization"]=page("esMX","localization","Idiomas y guía de la CE"),
}
L.guide.locales["ruRU"]={
 ["installation"]=page("ruRU","installation","Установка и обновления"),
 ["overview"]=page("ruRU","overview","Пакет поставщиков и потребители"),
 ["datastore"]=page("ruRU","datastore","DataStore"),
 ["datastore-achievements"]=page("ruRU","datastore-achievements","DataStore_Достижения"),
 ["datastore-auctions"]=page("ruRU","datastore-auctions","DataStore_Auctions"),
 ["datastore-characters"]=page("ruRU","datastore-characters","DataStore_Characters"),
 ["datastore-containers"]=page("ruRU","datastore-containers","DataStore_Containers"),
 ["datastore-crafts"]=page("ruRU","datastore-crafts","DataStore_Crafts"),
 ["datastore-currencies"]=page("ruRU","datastore-currencies","DataStore_Currencies"),
 ["datastore-inventory"]=page("ruRU","datastore-inventory","DataStore_Inventory"),
 ["datastore-mails"]=page("ruRU","datastore-mails","DataStore_Mails"),
 ["datastore-pets"]=page("ruRU","datastore-pets","DataStore_Pets"),
 ["datastore-quests"]=page("ruRU","datastore-quests","DataStore_Quests"),
 ["datastore-reputations"]=page("ruRU","datastore-reputations","DataStore_Reputations"),
 ["datastore-skills"]=page("ruRU","datastore-skills","DataStore_Skills"),
 ["datastore-spells"]=page("ruRU","datastore-spells","DataStore_Spells"),
 ["datastore-stats"]=page("ruRU","datastore-stats","DataStore_Stats"),
 ["datastore-talents"]=page("ruRU","datastore-talents","DataStore_Talents"),
 ["localization"]=page("ruRU","localization","Языки и руководство ЕС"),
}
L.guide.locales["koKR"]={
 ["installation"]=page("koKR","installation","설치 및 업데이트"),
 ["overview"]=page("koKR","overview","공급자 번들 및 소비자"),
 ["datastore"]=page("koKR","datastore","DataStore"),
 ["datastore-achievements"]=page("koKR","datastore-achievements","DataStore_Achievements에 대해"),
 ["datastore-auctions"]=page("koKR","datastore-auctions","DataStore_ 경매"),
 ["datastore-characters"]=page("koKR","datastore-characters","DataStore_Characters에 대한 정보"),
 ["datastore-containers"]=page("koKR","datastore-containers","DataStore_컨테이너"),
 ["datastore-crafts"]=page("koKR","datastore-crafts","DataStore_Crafts에 대한 정보"),
 ["datastore-currencies"]=page("koKR","datastore-currencies","DataStore_현재"),
 ["datastore-inventory"]=page("koKR","datastore-inventory","DataStore_Inventory(데이터샵)"),
 ["datastore-mails"]=page("koKR","datastore-mails","DataStore_메일"),
 ["datastore-pets"]=page("koKR","datastore-pets","DataStore_Pets에 대한 정보"),
 ["datastore-quests"]=page("koKR","datastore-quests","DataStore_Quests에 대한 정보"),
 ["datastore-reputations"]=page("koKR","datastore-reputations","DataStore_재량"),
 ["datastore-skills"]=page("koKR","datastore-skills","DataStore_Skills에 대해"),
 ["datastore-spells"]=page("koKR","datastore-spells","DataStore_Spells에 대한 정보"),
 ["datastore-stats"]=page("koKR","datastore-stats","DataStore_자력"),
 ["datastore-talents"]=page("koKR","datastore-talents","DataStore_Talents에 대한 정보"),
 ["localization"]=page("koKR","localization","언어 및 EC 가이드"),
}
L.guide.locales["zhCN"]={
 ["installation"]=page("zhCN","installation","安装和更新"),
 ["overview"]=page("zhCN","overview","供应商捆绑和消费者"),
 ["datastore"]=page("zhCN","datastore","DataStore"),
 ["datastore-achievements"]=page("zhCN","datastore-achievements","数据站_ 尝试"),
 ["datastore-auctions"]=page("zhCN","datastore-auctions","数据站_Auctions"),
 ["datastore-characters"]=page("zhCN","datastore-characters","数据序列(_C)"),
 ["datastore-containers"]=page("zhCN","datastore-containers","数据存储器(_C)"),
 ["datastore-crafts"]=page("zhCN","datastore-crafts","数据存储器_ 碎片"),
 ["datastore-currencies"]=page("zhCN","datastore-currencies","数据Store_当前"),
 ["datastore-inventory"]=page("zhCN","datastore-inventory","数据存储站_ 库存"),
 ["datastore-mails"]=page("zhCN","datastore-mails","数据存储(_M)"),
 ["datastore-pets"]=page("zhCN","datastore-pets","数据站(_P)"),
 ["datastore-quests"]=page("zhCN","datastore-quests","数据存储程序"),
 ["datastore-reputations"]=page("zhCN","datastore-reputations","数据站站点(_D)"),
 ["datastore-skills"]=page("zhCN","datastore-skills","数据Store_技能"),
 ["datastore-spells"]=page("zhCN","datastore-spells","数据站_ 显示器"),
 ["datastore-stats"]=page("zhCN","datastore-stats","数据Store_Stats"),
 ["datastore-talents"]=page("zhCN","datastore-talents","数据站_塔伦茨"),
 ["localization"]=page("zhCN","localization","语文和欧共体指南"),
}
L.guide.locales["zhTW"]={
 ["installation"]=page("zhTW","installation","安裝和更新"),
 ["overview"]=page("zhTW","overview","供應商捆綁和消費者"),
 ["datastore"]=page("zhTW","datastore","DataStore"),
 ["datastore-achievements"]=page("zhTW","datastore-achievements","資料站_ 嘗試"),
 ["datastore-auctions"]=page("zhTW","datastore-auctions","資料站_Auctions"),
 ["datastore-characters"]=page("zhTW","datastore-characters","資料序列(_C)"),
 ["datastore-containers"]=page("zhTW","datastore-containers","資料儲存器(_C)"),
 ["datastore-crafts"]=page("zhTW","datastore-crafts","資料儲存器_ 碎片"),
 ["datastore-currencies"]=page("zhTW","datastore-currencies","資料Store_當前"),
 ["datastore-inventory"]=page("zhTW","datastore-inventory","資料儲存站_ 庫存"),
 ["datastore-mails"]=page("zhTW","datastore-mails","資料儲存(_M)"),
 ["datastore-pets"]=page("zhTW","datastore-pets","資料站(_P)"),
 ["datastore-quests"]=page("zhTW","datastore-quests","資料儲存程式"),
 ["datastore-reputations"]=page("zhTW","datastore-reputations","資料站站點(_D)"),
 ["datastore-skills"]=page("zhTW","datastore-skills","資料Store_技能"),
 ["datastore-spells"]=page("zhTW","datastore-spells","資料站_ 顯示器"),
 ["datastore-stats"]=page("zhTW","datastore-stats","資料Store_Stats"),
 ["datastore-talents"]=page("zhTW","datastore-talents","資料站_塔倫茨"),
 ["localization"]=page("zhTW","localization","語文和歐共體指南"),
}
