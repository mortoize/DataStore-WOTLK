# DataStore_Mails

Contenido de buzón observado e información de caducidad.

Permite a este proveedor y inicie sesión en cada personaje para refrescar sus observaciones. Abra la ventana de juego pertinente cuando sea necesario (banco, buzón, casa de subastas o profesión). Otros caracteres y ventanas cerradas sólo pueden proporcionar datos de caché. El código de consumo debe comprobar la disponibilidad del proveedor y los horarios.

Referencia de implementación y API: Source/DataStore_Mails/. Se conservan métodos de módulos existentes y claves de carácter.

Nombres de los métodos públicos encontrados en el módulo: `GetMailAttachments`, `GetMailExpiry`, `GetMailInfo`, `GetMailItemCount`, `GetMailSender`, `GetMailSubject`, `GetMailboxLastVisit`, `GetNumExpiredMails`, `GetNumMails`, `IsMailBoxOpen`, `OnDisable`, `OnEnable`, `OnInitialize`, `SaveMailAttachmentToCache`, `SaveMailToCache`, `SetupOptions`.
