RISKY = [".exe", ".scr", ".js", ".docm", ".xlsm", ".zip"]

for name in ["essay.docx", "invoice.pdf.exe", "photos.zip", "budget.xlsm"]:
    risky = False
    for ending in RISKY:
        if name.lower().endswith(ending):
            risky = True
    if risky:
        print(f"{name:<18}Careful!")
    else:
        print(f"{name:<18}Probably fine")
