# 数据存储(_M)

被观察的邮箱内容和过期信息.

启用此提供者并登录每个字符以刷新其观察 。 需要时打开相关的游戏窗口(银行,邮箱,拍卖行或专业).  其他字符和已关闭的窗口只能提供缓存数据. 消费者代码必须检查供应商的可用性和时间戳。

执行和API参考: Source/DataStore_Mails/. 保留了现有的模块方法和字符密钥.

模块中发现的公用方法名称 : `GetMailAttachments`, `GetMailExpiry`, `GetMailInfo`, `GetMailItemCount`, `GetMailSender`, `GetMailSubject`, `GetMailboxLastVisit`, `GetNumExpiredMails`, `GetNumMails`, `IsMailBoxOpen`, `OnDisable`, `OnEnable`, `OnInitialize`, `SaveMailAttachmentToCache`, `SaveMailToCache`, `SetupOptions`.
