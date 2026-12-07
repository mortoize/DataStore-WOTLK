# DataStore_Mails

Observed mailbox contents and expiry information.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Mails/. Existing module methods and character keys are preserved.

Public method names found in the module: `GetMailAttachments`, `GetMailExpiry`, `GetMailInfo`, `GetMailItemCount`, `GetMailSender`, `GetMailSubject`, `GetMailboxLastVisit`, `GetNumExpiredMails`, `GetNumMails`, `IsMailBoxOpen`, `OnDisable`, `OnEnable`, `OnInitialize`, `SaveMailAttachmentToCache`, `SaveMailToCache`, `SetupOptions`.
