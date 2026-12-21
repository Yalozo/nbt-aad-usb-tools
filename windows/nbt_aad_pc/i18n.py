"""Shared installer messages. Russian is the default for existing profiles."""
from contextlib import contextmanager
from contextvars import ContextVar

LANGUAGES = {'ru': 'Русский', 'en': 'English'}
_language = ContextVar('nbt_aad_language', default='ru')


@contextmanager
def using_language(language):
    token = _language.set(language)
    try:
        yield
    finally:
        _language.reset(token)


def tr(message, language=None):
    if (language or _language.get()) == 'en':
        return ENGLISH.get(message, message)
    return message


ENGLISH = {
    'Повторяющийся файл релиза: ': 'Duplicate release asset: ',
    'В релизе отсутствует kombi-player.': 'The release is missing kombi-player.',
    'Комплект не содержит kombi-player. Скачайте релиз заново.': 'The package is missing kombi-player. Download the release again.',
    'kombi-player установлен.': 'kombi-player is installed.',
    'kombi-player: файл не является корректным ARM ELF32.': 'kombi-player is not a valid ARM ELF32 file.',
    'kombi-player отсутствует.': 'kombi-player is absent.',
    'Неверный порт SSH.': 'Invalid SSH port.',
    'Введите пароль root.': 'Enter the root password.',
    'Ожидалось подключение к QNX на NBT Evo.': 'Expected a QNX connection to NBT Evo.',
    'Неизвестный узел QNX: ': 'Unknown QNX node: ',
    'После входа по SSH не удалось определить систему и узел ГУ. ': 'SSH login succeeded. Could not identify the head unit OS and node. ',
    'Вход по SSH выполнен на %s. Проверка каталога /fs/sda0/opt/hmi/ID5 на hu-omap не прошла. ': 'SSH login to %s succeeded. The directory check for /fs/sda0/opt/hmi/ID5 on hu-omap failed. ',
    'На ГУ отсутствует каталог интерфейса ID5 (/fs/sda0/opt/hmi/ID5). Для установки NBT-AAD требуется NBT Evo с прошивкой ID5 или ID6. Штатная прошивка ID4 не поддерживается.': 'The ID5 interface directory (/fs/sda0/opt/hmi/ID5) is missing from the head unit. NBT-AAD requires an NBT Evo with ID5 or ID6 firmware. Stock ID4 firmware is unsupported.',
    'ГУ вернуло неожиданный ответ при проверке интерфейса ID5/ID6.': 'The head unit returned an unexpected response during the ID5/ID6 interface check.',
    'Несовместимое ГУ': 'Unsupported head unit',
    'Вход по SSH выполнен на %s. Не удалось проверить права на hu-omap через pidin. ': 'SSH login to %s succeeded. Could not verify privileges on hu-omap with pidin. ',
    'Не удалось определить PID проверяемой оболочки ГУ.': 'Could not identify the head unit shell process.',
    'Root-доступ на hu-omap не подтверждён: эффективный UID должен быть 0.': 'Root access on hu-omap could not be verified. The effective UID must be 0.',
    'Перезагрузка ГУ запрошена. Дождитесь появления штатного меню.': 'Head unit restart requested. Wait for the standard menu to return.',
    'Команда перезагрузки завершилась ошибкой: ': 'Restart command failed: ',
    'Файлы обработаны успешно, но команда перезагрузки завершилась ошибкой: ': 'The file operation succeeded, but the restart command failed: ',
    'Команда перезагрузки отправлена, SSH закрылся. Дождитесь загрузки ГУ.': 'Restart command sent and SSH disconnected. Wait for the head unit to start.',
    'Перезагрузку подтвердить не удалось: ': 'Could not confirm the restart: ',
    'Файлы обработаны успешно, но перезагрузку подтвердить не удалось: ': 'The file operation succeeded, but the restart could not be confirmed: ',
    'Неизвестная операция.': 'Unknown operation.',
    'Неизвестный режим удаления.': 'Unknown removal mode.',
    'Нужен установщик версии 0.3.0 или новее с поддержкой SSH.': 'Installer 0.3.0 or later with SSH support is required.',
    'Не выбран комплект NBT-AAD.': 'Select an NBT-AAD package.',
    'Комплект слишком велик для временной загрузки на ГУ.': 'The package is too large to upload to the head unit.',
    'Подключение по SSH к %s:%s…': 'Connecting via SSH to %s:%s…',
    'Проверка ГУ пройдена: ': 'Head unit verified: ',
    'Версия прошивки NBT Evo: ': 'NBT Evo firmware version: ',
    'Версию прошивки NBT Evo прочитать не удалось.': 'Could not read the NBT Evo firmware version.',
    'Отправка команды перезагрузки ГУ…': 'Sending the head unit restart command…',
    'Не удалось создать временный каталог в /var/opt на hu-omap. Установка и удаление ещё не запускались. ': 'Could not create a staging directory in /var/opt on hu-omap. Installation and removal have yet to start. ',
    'Передача и проверка %s (%s/%s)': 'Uploading and verifying %s (%s/%s)',
    'Проверка установки без изменений…': 'Checking the installation without making changes…',
    'Установщик не подтвердил готовность к операции.': 'The installer did not confirm readiness.',
    'Выполнение операции… Не отключайте питание и ENET.': 'Performing the operation. Keep power and ENET connected.',
    'Нет подтверждения успешной операции. Проверьте журнал.': 'The operation was not confirmed. Check the log.',
    'Резервные копии удалены.': 'Backups removed.',
    'Результат на ГУ проверен. ': 'Verified the result on the head unit. ',
    'Резервные копии остаются на ГУ.': 'Backups remain on the head unit.',
    'Файлы установлены/удалены, но временную загрузку очистить не удалось: ': 'The file operation succeeded, but the temporary upload could not be removed: ',
    'Установка / обновление завершены.': 'Installation / update complete.',
    'NBT-AAD удалён. ': 'NBT-AAD removed. ',
    'Настройки сохранены на ГУ.': 'Settings were kept on the head unit.',
    'Настройки, резервные копии и временные файлы удалены.': 'Settings, backups, and temporary files were removed.',
    '\nПерезагрузка отключена в настройках.': '\nRestart is disabled in settings.',
    'Сбой до запуска установки или удаления.': 'The error occurred before installation or removal started.',
    'Полная очистка не подтверждена. Часть файлов и копий могла быть уже удалена.': 'Full cleanup could not be confirmed. Some files and backups may already have been removed.',
    'Временный каталог этой операции на hu-omap: ': 'Temporary directory for this operation on hu-omap: ',
    'Недопустимый путь очистки.': 'Invalid cleanup path.',
    'Установленный NBT-AAD': 'Installed NBT-AAD',
    'Установленный плагин': 'Installed plugin',
    ': отсутствует или недоступен.': ': missing or unavailable.',
    ': файл не является корректным ARM ELF32.': ': invalid ARM ELF32 file.',
    'номер сборки не найден в файле': 'build number missing from file',
    'версия не определена': 'version unknown',
    ' (наличие файла не означает применение правил).': ' (the file alone does not indicate that rules are active).',
    'Утилита pf_aa: ': 'pf_aa utility: ',
    'pf_aa встроен в nbt-aad: %s.': 'pf_aa is built into nbt-aad: %s.',
    'PF: утилита настройки в установленном комплекте не обнаружена.': 'PF utility was not detected in the installed package.',
    'PF: файл утилиты не является корректным ARM ELF32.': 'PF utility is not a valid ARM ELF32 file.',
    'Не удалось проверить PF. ': 'Could not verify PF. ',
    'Проверка PF пройдена.': 'PF verification passed.',
    'Файлы PF проверены. Правила сейчас не активны; требуется перезагрузка ГУ.': 'PF files are verified. The rules are not active; restart the head unit.',
    'Проверка PF выявила неполную настройку. Подробности выше.': 'PF verification found an incomplete configuration. See details above.',
    'Проверка PF завершилась с кодом %s.': 'PF verification exited with code %s.',
    'Отправляю ECUReset 11 01 для ГУ 0x63 через %s:6801.': 'Sending ECUReset 11 01 to head unit 0x63 via %s:6801.',
    'Недопустимая длина ответа HSFZ.': 'Invalid HSFZ response length.',
    'Шлюз сообщил о недоступности ГУ для перезагрузки.': 'The gateway reported that the head unit is unavailable for restart.',
    'ГУ подтвердило ECUReset ответом 51 01. Дождитесь загрузки штатного меню.': 'The head unit acknowledged ECUReset with 51 01. Wait for the standard menu.',
    'ГУ отклонило ECUReset (NRC 0x%02X).': 'The head unit rejected ECUReset (NRC 0x%02X).',
    'Запрос ECUReset отправлен, ответ ГУ не получен. Проверьте перезагрузку ГУ.': 'ECUReset was sent without a confirmed reply. Check whether the head unit restarted.',
    'Утилита pf_aa: файл не является корректным ARM ELF32.': 'pf_aa utility: invalid ARM ELF32 file.',
    'Утилита pf_aa: отсутствует (в старых релизах её может не быть).': 'pf_aa utility: missing (older releases may omit it).',
    ' файлов)': ' files)',
    ' файлов: ': ' files: ',
    'Комплект совпадает по SHA-256 всех ': 'Package matches the SHA-256 of all ',
    'Точного совпадения со скачанными комплектами нет. Номера выше прочитаны из файлов; соответствие одному релизу не подтверждено.': 'No exact match with a downloaded package. Build numbers above came from the files; a specific release could not be confirmed.',
    'Нет данных для определения версии NBT-AAD.': 'No information available to identify the NBT-AAD version.',
    'Ожидался IPv4-адрес: ': 'Expected an IPv4 address: ',
    'Нужен локальный адрес ENET, а не интернет-адрес: ': 'Use a local ENET address: ',
    'Сообщение relay превышает допустимый размер.': 'Relay message exceeds the size limit.',
    'Relay прислал данные после завершения операции.': 'The relay sent data after the operation completed.',
    'Переполнение буфера relay.': 'Relay buffer overflow.',
    'Неизвестный код завершения relay: ': 'Unknown relay completion status: ',
    'Лишние данные после кода завершения relay.': 'Unexpected data after the relay completion status.',
    'Неизвестная команда relay: 0x%02X.': 'Unknown relay command: 0x%02X.',
    'Недопустимая длина сообщения relay.': 'Invalid relay message length.',
    'Переполнение диагностического буфера.': 'Diagnostic buffer overflow.',
    'Недопустимая длина HSFZ: ': 'Invalid HSFZ length: ',
    'Недопустимый тип HSFZ: 0x%04X.': 'Invalid HSFZ type: 0x%04X.',
    'Заблокирована UDS routine 31 01 FD EE 38. Открытие SSH остановлено.': 'UDS routine 31 01 FD EE 38 was blocked. SSH activation stopped.',
    'Автомобиль не ответил на поиск шлюза BMW.': 'The vehicle did not respond to BMW gateway discovery.',
    'Шлюз BMW не найден однозначно. Укажите IP диагностики вручную; при необходимости также IPv4 Ethernet-адаптера ПК.': 'Could not identify a single BMW gateway. Enter the diagnostic IP manually and specify the ENET adapter IPv4 address if needed.',
    'Диагностический шлюз BMW: %s:6801.': 'BMW diagnostic gateway: %s:6801.',
    'VIN автомобиля (шлюз BMW): ': 'Vehicle VIN (BMW gateway): ',
    'VIN, записанный в ГУ: ': 'VIN stored in the head unit: ',
    'Сетевое подключение прервалось. Повторяем подключение перед открытием SSH.': 'The network connection dropped. Reconnecting before requesting SSH activation.',
    'Не удалось подключиться к диагностике автомобиля.': 'Could not connect to vehicle diagnostics.',
    'Соединение для открытия SSH установлено.': 'Connected for SSH activation.',
    'Диагностическое соединение закрылось. Ожидаем результат открытия SSH.': 'The diagnostic connection closed. Waiting for the SSH activation result.',
    'Ошибка передачи ответа автомобиля (': 'Could not forward the vehicle response (',
    'Соединение с сервисом открытия SSH закрылось. Результат открытия SSH не подтверждён.': 'The connection to the SSH activation service closed. SSH activation could not be confirmed.',
    'Ожидалось бинарное сообщение relay.': 'Expected a binary relay message.',
    'Диагностическая связь с автомобилем прервана.': 'The vehicle diagnostic connection was interrupted.',
    'Relay завершился с неполным диагностическим кадром.': 'The relay ended with an incomplete diagnostic frame.',
    'Получен отказ в открытии SSH. Запрос автоматически не повторяется.': 'SSH activation was declined. The request will not be retried automatically.',
    'Истекло время ожидания открытия SSH. Запрос автоматически не повторяется.': 'SSH activation timed out. The request will not be retried automatically.',
    'Запрос открытия SSH выполнен. Проверяем вход.': 'SSH activation request completed. Checking access.',
    'Результат открытия SSH не подтверждён (': 'SSH activation could not be confirmed (',
    '). Проверьте интернет и ENET.': '). Check your internet and ENET connections.',
    'Недопустимый адрес скачивания.': 'Invalid download URL.',
    'Размер загружаемого файла превышает ограничение.': 'The download exceeds the size limit.',
    'Релиз должен содержать один nbt-aad и один release(s).zip.': 'A release must contain one nbt-aad file and one release(s).zip archive.',
    'В релизе несколько файлов pf_aa.': 'The release contains multiple pf_aa files.',
    'Недопустимый размер файла релиза.': 'Invalid release file size.',
    'Файл находится за пределами официального проекта.': 'The file is outside the official project.',
    'GitHub не предоставил SHA-256 файла. Автоустановка остановлена.': 'GitHub did not provide a SHA-256 digest. Automatic installation stopped.',
    'Не удалось получить список релизов GitHub.': 'Could not retrieve releases from GitHub.',
    'Файл не является ARM ELF32 для NBT Evo.': 'The file is not an ARM ELF32 binary for NBT Evo.',
    'Слишком много файлов в архиве плагина.': 'Too many files in the plugin archive.',
    'Небезопасный путь в архиве плагина.': 'Unsafe path in the plugin archive.',
    'Неизвестный состав плагина: ': 'Unrecognized plugin contents: ',
    'Повторяющийся или слишком большой файл плагина.': 'Duplicate or oversized plugin file.',
    'В архиве нет единого полного комплекта из пяти файлов плагина.': 'The archive does not contain a single complete set of five plugin files.',
    'Архив ресурсов слишком большой.': 'The resource archive is too large.',
    'Повреждён архив ресурсов: ': 'Corrupt resource archive: ',
    'Пустой файл ': 'Empty file ',
    'Некорректное описание сохранённого комплекта.': 'Invalid cached package metadata.',
    'В комплекте нет сведений о релизе.': 'The package is missing release information.',
    'Сохранённый комплект неполон.': 'The cached package is incomplete.',
    'Недопустимый файл в кэше: ': 'Invalid cached file: ',
    'Сохранённый файл изменился: ': 'The cached file has changed: ',
    'Ссылка вместо сохранённого комплекта недопустима.': 'A cached package cannot be a symlink.',
    'Скачивание ': 'Downloading ',
    'Не совпали размер или SHA-256: ': 'File size or SHA-256 does not match: ',
    'Некорректный указатель на сохранённый комплект.': 'Invalid cached package pointer.',
    'Выберите сохранённый комплект из списка.': 'Select a downloaded package from the list.',
    'Не удалось прочитать список сохранённых комплектов: ': 'Could not list cached packages: ',
    'Пропущен повреждённый комплект ': 'Skipping corrupt package ',
    'Команда ГУ не завершилась успешно (код %s). %s': 'The head unit command failed (exit code %s). %s',
    '\n\nПроверьте подключение кабеля ENET к автомобилю и убедитесь, что зажигание включено.': '\n\nCheck that the ENET cable is connected to the vehicle and the ignition is on.',
    'Подключение к неизвестному ГУ отменено.': 'Connection to an unknown head unit cancelled.',
    'Не удалось подключиться к ГУ по SSH: ': 'Could not connect to the head unit via SSH: ',
    'ГУ не завершило команду за отведённое время. Состояние нужно проверить.': 'The head unit command timed out. Check its status.',
    'Слишком большой ответ ГУ.': 'The head unit response is too large.',
    'Соединение закрылось до подтверждения выполнения команды.': 'The connection closed before command completion was confirmed.',
    'Соединение закрылось без кода завершения. ': 'The connection closed without an exit status. ',
    'Связь с ГУ по SSH прервана: ': 'The SSH connection to the head unit was interrupted: ',
    'Не совпала контрольная сумма загруженного файла.': 'The uploaded file checksum did not match.',
    'Файл %s: ожидалось %s байт, SHA-256 %s; получено %s байт, SHA-256 %s.': 'File %s: expected %s bytes, SHA-256 %s; received %s bytes, SHA-256 %s.',
    ' Повторяю передачу временного файла (2/2).': ' Retrying the temporary file transfer (2/2).',
    'Найдено несколько QNX SSH: %s. Укажите IP нужного ГУ вручную.': 'Multiple QNX SSH servers found: %s. Enter the head unit IP manually.',
    'SSH подтверждён: QNX, %s, root на hu-omap.': 'SSH verified: QNX, %s, root on hu-omap.',
    'Для диагностики и SSH должен использоваться один выбранный IPv4 Ethernet ПК.': 'Diagnostics and SSH must use the same selected ENET adapter IPv4 address.',
    'Проверка доступа к головному устройству…': 'Checking head unit access…',
    'SSH уже доступен: %s:%s. Проверка входа…': 'SSH is already available at %s:%s. Checking login…',
    'Для автоматического открытия SSH укажите стандартный порт 22.': 'Automatic SSH activation requires the standard port 22.',
    'Не удалось выполнить поиск автомобиля по ENET: ': 'Could not discover the vehicle via ENET: ',
    'SSH не найден. Проверяем связь с ГУ перед открытием доступа.': 'SSH was not found. Checking head unit diagnostics before requesting access.',
    'Поиск SSH после активации: попытка %s из 3…': 'Looking for SSH after activation: attempt %s of 3…',
    'Проверяем доступность SSH после ошибки ответа сервиса.': 'Checking SSH availability after an unexpected service response.',
    'Запрос выполнен, но SSH на ГУ не найден. Операция остановлена. Проверьте IP головного устройства и маршрут через ENET.': 'The activation request completed, but head unit SSH was not found. The operation stopped. Check the head unit IP and the ENET route.',
    'Диагностический шлюз доступен, но ГУ по адресу 0x63 не ответило. Запрос на открытие SSH не отправлен.': 'The diagnostic gateway is reachable, but the head unit at address 0x63 did not reply. The SSH activation request was not sent.',
    'Головное устройство ответило на диагностический запрос. Запрашиваем открытие SSH.': 'The head unit replied to diagnostics. Requesting SSH activation.',
    '\nЕсли ГУ доустановлено, проверьте Ethernet-подключение самого ГУ (OABR).': '\nIf the head unit was retrofitted, check its Ethernet connection (OABR).',
    'Подключите кабель ENET к автомобилю и включите зажигание.': 'Connect the ENET cable to the vehicle and switch on the ignition.',
    'Оставьте IP-адреса пустыми для автоматического поиска по активным интерфейсам Ethernet и Wi-Fi. Если здесь указан IPv4 компьютера, поиск пройдёт только через этот адрес. Этот же адрес используется для исходящего SSH-подключения.': 'Leave the IP fields blank to search active Ethernet and Wi-Fi interfaces automatically. If a computer IPv4 address is entered here, discovery and outgoing SSH connections use that address.',
    'Поиск шлюза BMW через %s (%s)…': 'Searching for a BMW gateway via %s (%s)…',
    'Ошибка поиска через %s: %s': 'Discovery failed via %s: %s',
    'Не удалось получить список сетевых интерфейсов.': 'Could not list network interfaces.',
    'Нет подходящего активного интерфейса Ethernet или Wi-Fi с IPv4.': 'No active Ethernet or Wi-Fi interface with a usable IPv4 address.',
    'Не удалось отправить запрос поиска. Подробности в журнале.': 'Could not send the discovery request. See the log for details.',
    'Шлюз BMW %s найден через %s (%s).': 'Found BMW gateway %s via %s (%s).',
    'Найдено несколько шлюзов BMW. Укажите IP диагностики вручную.': 'Multiple BMW gateways found. Enter the diagnostic IP manually.',
    'Проверяет установленные версии программы и плагина, файлы и запущенный процесс. При закрытом SSH автоматически открывает доступ.': 'Checks installed app and plugin versions, files, and the running process. Opens SSH automatically if needed.',
    'Состояние': 'Status',
    'Устанавливает выбранный релиз или обновляет имеющийся Android Auto. Настройки сохраняются, прежние файлы помещаются в резервную копию. Можно выбрать сохранённый комплект.': 'Installs the selected release or updates your existing Android Auto. It keeps your settings and backs up the previous files. You can select a downloaded package.',
    'Установить / обновить': 'Install / Update',
    'Обычное удаление Android Auto и пункта меню. Настройки подключения, nbt-aad.env и резервные копии остаются на ГУ. При повторной установке настройки используются снова. Скачанный комплект не нужен.': 'Removes Android Auto and its menu item. Connection settings, nbt-aad.env, and backups remain on the head unit. Settings are reused when you reinstall. No release download is needed.',
    'Удалить': 'Uninstall',
    'Очистить ГУ': 'Full Cleanup',
    'Полностью удаляет NBT-AAD: программу, плагин, настройки, резервные копии нашего установщика, его временные загрузки и известные журналы/файлы состояния. Восстановление из этих копий станет невозможно. Требуется подтверждение. Очистка также убирает стандартные правила pf_aa из сетевого фильтра. Это не заводской сброс: SSH, CarPlay и сопряжения Bluetooth сохраняются.': 'Removes NBT-AAD, including the program, plugin, settings, installer backups, temporary uploads, and known logs and state files. You will be asked to confirm. Cleanup also removes the standard pf_aa rules from the packet filter. The cleanup preserves SSH, CarPlay, and Bluetooth pairings.',
    'Отправляет ECUReset 11 01 для ГУ 0x63 через диагностический шлюз. Не устанавливает и не удаляет Android Auto. Не зависит от флажка перезагрузки после установки. Дождитесь загрузки штатного меню.': 'Sends ECUReset 11 01 to the head unit through its diagnostic gateway. This button works independently of the automatic restart option. Wait for the standard menu to return.',
    'Перезагрузить ГУ': 'Restart Head Unit',
    'Скачать заранее': 'Download Ahead',
    'Скачивает выбранный интернет-релиз на компьютер и проверяет его файлы. Готовый комплект получает отметку «Скачан» в списке релизов.': 'Downloads and verifies the selected release. The release is then marked “Downloaded” in the list.',
    'Отправить лог': 'Send Log',
    'Подготавливает письмо разработчику с текущим журналом во вложении. Проверьте журнал и отправьте письмо из своего почтового приложения.': 'Prepares an email draft with the current log attached. Review the log and send the draft from your mail app.',
    'Получает список доступных релизов NBT-AAD из GitHub. Нужен интернет. Головное устройство не изменяется.': 'Gets the available NBT-AAD releases from GitHub. Requires internet access. Leaves the head unit untouched.',
    'Проверить релизы': 'Check Releases',
    'Требования': 'Requirements',
    (
        "CarPlay не требуется. Используйте Wi-Fi Direct или USB (бета) в настройках Android Auto на ГУ, затем Restart.\n"
        "\n"
        "Кодирование по списку автора, все значения aktiv.\n"
        "3000 HMI — REMOTE_HMI, A4A, A4A_REMOTE_APPS\n"
        "(в списке автора A4A_REMOTE_APS; сверяйте с CAFD).\n"
        "3002 AUDIO_TUNER_TRAFFIC — A4A_ANDROID.\n"
        "3003 TELEFON_TELEMATIK_ONLINE — A4A_WIRELESS_ANDROID.\n"
        "\n"
        "Дополнительно для Wi-Fi Direct, раздел 3000 HMI.\n"
        "ENT_MIRACAST, ENT_MC_WLAN_STREAM_DMP,\n"
        "ENT_MIRACAST_DISPLAY_SETTINGS, WLAN_WIFI_DIRECT,\n"
        "WLAN_STATUS, WLAN_AP — aktiv.\n"
        "Manage Mobile Devices → Settings → Vehicle WiFi — включить.\n"
        "\n"
        "Для Wi-Fi Direct нужны Wi-Fi/Miracast, для USB — кабель с передачей данных. Кодирование выполняется отдельно.\n"
        "\n"
        "Актуальный список автора\n"
        "https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/blob/main/coding-requirements.md"
    ): (
        "CarPlay is not required. Use Wi-Fi Direct or USB (beta) in the head unit's Android Auto settings, then Restart.\n"
        "\n"
        "Coding from the author's list, all values aktiv.\n"
        "3000 HMI — REMOTE_HMI, A4A, A4A_REMOTE_APPS\n"
        "(A4A_REMOTE_APS in the author's list; check the CAFD).\n"
        "3002 AUDIO_TUNER_TRAFFIC — A4A_ANDROID.\n"
        "3003 TELEFON_TELEMATIK_ONLINE — A4A_WIRELESS_ANDROID.\n"
        "\n"
        "Additionally for Wi-Fi Direct, under 3000 HMI.\n"
        "ENT_MIRACAST, ENT_MC_WLAN_STREAM_DMP,\n"
        "ENT_MIRACAST_DISPLAY_SETTINGS, WLAN_WIFI_DIRECT,\n"
        "WLAN_STATUS, WLAN_AP — aktiv.\n"
        "Manage Mobile Devices → Settings → Vehicle WiFi — enable.\n"
        "\n"
        "Wi-Fi Direct needs Wi-Fi/Miracast; USB needs a data cable. Apply the coding separately.\n"
        "\n"
        "Current list from the author\n"
        "https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/blob/main/coding-requirements.md"
    ),
    'Беспроводной Android Auto': 'Wireless Android Auto',
    'BMW и MINI с NBT Evo · бесплатный установщик ': 'BMW and MINI with NBT Evo · free installer ',
    '\nCarPlay не требуется. Используйте Wi-Fi Direct или USB (бета). Кодирование — в «Требованиях».': '\nCarPlay is not required. Use Wi-Fi Direct or USB (beta). See Requirements for coding.',
    'Исходный проект NBT-AAD': 'NBT-AAD project',
    'Мой бортжурнал на Drive2': 'My Drive2 journal',
    'IP головного устройства': 'Head unit IP',
    'Пароль root': 'Root password',
    'Порт SSH': 'SSH port',
    'IP диагностики (пусто = поиск)': 'Diagnostic IP (blank = auto)',
    'IPv4 Ethernet ПК (необязательно)': 'ENET adapter IPv4 (optional)',
    'Релиз NBT-AAD': 'NBT-AAD release',
    'Показывать бета-релизы из интернета': 'Show online beta releases',
    'Выбранный релиз недоступен — обновите список или выберите другой': 'Selected release unavailable. Refresh the list or select another.',
    'Перезагрузить ГУ после успеха': 'Restart head unit on success',
    'Готово к работе': 'Ready to work',
    'Журнал: ': 'Log: ',
    '. Пароль не сохраняется в настройках или журнале.': '. Your password is kept out of settings and logs.',
    '[пароль скрыт]': '[password hidden]',
    'Первое подключение к ГУ': 'First connection to the head unit',
    '\nКлюч SSH: ': '\nSSH key: ',
    'Адрес: ': 'Address: ',
    '\n\nСохранить этот ключ для вашего ГУ? При последующих подключениях он будет проверяться.': '\n\nSave this key for your head unit? It will be verified on future connections.',
    'Операция остановлена — смотрите журнал': 'Operation stopped. See the log.',
    'ОШИБКА: ': 'ERROR: ',
    'Операция не завершена': 'Operation incomplete',
    '\n\nПри ошибке открытия SSH автоматического повтора нет. Не повторяйте установку при незавершённом откате.': '\n\nAn SSH activation failure stops the operation. If rollback did not finish, check the head unit before retrying the installation.',
    'Готово': 'Done',
    'Выберите релиз из списка.': 'Select a release from the list.',
    'Подходящих релизов не найдено. Проверьте настройки бета-релизов.': 'No matching releases found. Check the beta release setting.',
    'Скачанный комплект недоступен. Обновите список релизов.': 'The downloaded package is unavailable. Refresh the release list.',
    'Сохранённый комплект: ': 'Downloaded package: ',
    'Выбран релиз: ': 'Selected release: ',
    'Полное удаление NBT-AAD': 'Remove all NBT-AAD files',
    'Будут безвозвратно удалены программа и плагин NBT-AAD, настройки /opt/aa и /var/opt/aa, все резервные копии нашего установщика, его временные загрузки и известные файлы NBT-AAD в RAM.\n\nОткат из этих резервных копий станет невозможен. Общие кэши HMI, системные журналы, активация SSH, CarPlay и сопряжения телефона сохраняются. Файлы на ПК и флешке сохраняются.\n\nВыполнить полное удаление?': 'This permanently removes NBT-AAD, including the program, plugin, settings in /opt/aa and /var/opt/aa, installer backups, temporary uploads, and known NBT-AAD files in RAM.\n\nThese backups will no longer be available for rollback. Shared HMI caches, system logs, SSH access, CarPlay, and phone pairings are preserved. Files on your computer and USB drive are preserved.\n\nContinue with full cleanup?',
    'Параметры подключения': 'Connection settings',
    'Перезагрузка головного устройства…': 'Restarting the head unit…',
    'Работа с головным устройством…': 'Working with the head unit…',
    'Выбор релиза': 'Release selection',
    'Скачивание комплекта на ноутбук…': 'Downloading the package…',
    'Комплект готов: ': 'Package ready: ',
    'Найдено релизов: ': 'Releases found: ',
    'Проверка релизов GitHub…': 'Checking GitHub releases…',
    'БЕТА · ': 'BETA · ',
    'Скачан · ': 'Downloaded · ',
    'Последний подходящий релиз автоматически': 'Latest matching release (automatic)',
    'Журнал NBT-AAD PC ': 'NBT-AAD PC log ',
    'Здравствуйте! Прилагаю журнал установщика.\n\nОписание проблемы:\n': 'Hello! The installer log is attached.\n\nIssue description:\n',
    'Подготовка письма': 'Preparing email',
    'Письмо с журналом сохранено': 'Log email saved',
    'Откройте файл письма в почтовой программе:\n': 'Open the draft in your mail app:\n',
    'Дождитесь завершения операции перед закрытием программы.': 'Wait for the operation to finish before closing the app.',
    'Операция выполняется': 'Operation in progress',
    'Язык / Language': 'Язык / Language',
    'Неверный IP головного устройства.': 'Invalid head unit IP address.',
    'Стабильный интернет нужен для открытия SSH на ГУ, если он ещё закрыт.': 'A stable internet connection is required if SSH on the head unit is closed.',
}
