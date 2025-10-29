def season(m):
    m=m.lower()[:3]
    if m in ("dec","jan","feb"): return "Winter"
    if m in ("mar","apr","may"): return "Spring"
    if m in ("jun","jul","aug"): return "Summer"
    return "Autumn"
print(season("October"), season("Jul"))
