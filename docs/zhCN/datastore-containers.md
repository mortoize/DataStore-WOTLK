# 数据存储器(_C)

被观察的袋子和银行内装物。 银行的数据需要银行访问。

启用此提供者并登录每个字符以刷新其观察 。 需要时打开相关的游戏窗口(银行,邮箱,拍卖行或专业).  其他字符和已关闭的窗口只能提供缓存数据. 消费者代码必须检查供应商的可用性和时间戳。

执行和API参考: Source/DataStore_Containers/. 保留了现有的模块方法和字符密钥.

模块中发现的公用方法名称 : `ClientDate`, `ClientHour`, `ClientMinute`, `DBUpdaters`, `DeleteGuild`, `GetContainer`, `GetContainerCooldownInfo`, `GetContainerInfo`, `GetContainerItemCount`, `GetContainerSize`, `GetContainers`, `GetCooldown`, `GetCount`, `GetDBVersion`, `GetFreeSlots`, `GetGuildBankFaction`, `GetGuildBankItemCount`, `GetGuildBankMoney`, `GetGuildBankTab`, `GetGuildBankTabIcon`, `GetGuildBankTabItemCount`, `GetGuildBankTabLastUpdate`, `GetGuildBankTabName`, `GetGuildBankTabSuppliers`, `GetGuildMemberBankTabInfo`, `GetLink`, `GetNumBagSlots`, `GetNumBankSlots`, `GetNumFreeBagSlots`, `GetNumFreeBankSlots`, `GetSize`, `GetSlotInfo`, `ImportGuildBankTab`, `OnDisable`, `OnEnable`, `OnInitialize`, `RejectBankTabRequest`, `RequestGuildMemberBankTab`, `SendBankTabToGuildMember`, `ServerHour`, `ServerMinute`, `SetDBVersion`.
