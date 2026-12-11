days_since_update = 45
days_since_backup = 200
uses_admin_account = True

if days_since_update > 30:
    print("Install updates: it's been", days_since_update, "days.")
if days_since_backup > 7:
    print("Back up your files: it's been", days_since_backup, "days.")
if uses_admin_account:
    print("Use a standard account for everyday work.")
