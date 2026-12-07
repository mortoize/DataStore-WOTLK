# 資料儲存(_M)

被觀察的郵箱內容和過期資訊.

啟用此提供者並登入每個字元以重新整理其觀察 。 需要時開啟相關的遊戲視窗(銀行,郵箱,拍賣行或專業).  其他字元和已關閉的視窗只能提供快取資料. 消費者程式碼必須檢查供應商的可用性和時間戳。

執行和API參考: Source/DataStore_Mails/. 保留了現有的模組方法和字元金鑰.

模組中發現的公用方法名稱 : `GetMailAttachments`, `GetMailExpiry`, `GetMailInfo`, `GetMailItemCount`, `GetMailSender`, `GetMailSubject`, `GetMailboxLastVisit`, `GetNumExpiredMails`, `GetNumMails`, `IsMailBoxOpen`, `OnDisable`, `OnEnable`, `OnInitialize`, `SaveMailAttachmentToCache`, `SaveMailToCache`, `SetupOptions`.
