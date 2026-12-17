"""Sales target panel core: attainment, pace projection, ranking."""
DEMO={"day":18,"daysInPeriod":30,"sellers":[
 {"name":"Ana","target":60000,"sold":55200,"deals":46},
 {"name":"Bruno","target":50000,"sold":39000,"deals":31},
 {"name":"Carla","target":45000,"sold":28800,"deals":24},
 {"name":"Diego","target":40000,"sold":20400,"deals":17}]}
def panel(data):
    day=int(data.get("day",0)); total_days=int(data.get("daysInPeriod",0))
    sellers=data.get("sellers") or []
    if not (1<=day<=total_days): raise ValueError("day must be within 1..daysInPeriod")
    if not sellers: raise ValueError("sellers required")
    remaining=total_days-day; rows=[]
    for s in sellers:
        target=float(s["target"]); sold=float(s["sold"]); deals=int(s.get("deals",0))
        if target<=0 or sold<0: raise ValueError("target > 0 and sold >= 0")
        projected=sold/day*total_days
        need=max(0.0,target-sold)
        rows.append({"name":str(s["name"]),"target":target,"sold":sold,"deals":deals,
          "attainmentPct":round(100*sold/target,2),"projected":round(projected,2),
          "projectedPct":round(100*projected/target,2),
          "neededPerDay":round(need/remaining,2) if remaining else (0.0 if need==0 else None),
          "avgTicket":round(sold/deals,2) if deals else 0.0,
          "status":"achieved" if sold>=target else ("on-pace" if projected>=target else "behind")})
    rows.sort(key=lambda r:-r["attainmentPct"])
    for i,r in enumerate(rows,1): r["rank"]=i
    tt=sum(r["target"] for r in rows); ts=sum(r["sold"] for r in rows)
    return {"day":day,"daysInPeriod":total_days,"remainingDays":remaining,"sellers":rows,
      "team":{"target":tt,"sold":ts,"attainmentPct":round(100*ts/tt,2),
              "projected":round(ts/day*total_days,2),
              "deals":sum(r["deals"] for r in rows)}}
def grafico_svg():
    d=panel(DEMO); parts=[]
    for i,r in enumerate(d["sellers"]):
        y=70+i*64; wdt=int(520*min(1,r["attainmentPct"]/100))
        parts.append(f'<text x="30" y="{y+24}" fill="#ecffd8" font-family="sans-serif" font-size="18">{r["name"]}</text><rect x="180" y="{y}" width="{wdt}" height="34" rx="17" fill="#b6ff3c"/><text x="{195+wdt}" y="{y+24}" fill="#b6ff3c" font-family="sans-serif" font-size="18">{r["attainmentPct"]}%</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 360"><rect width="820" height="360" fill="#16240a"/>'
      f'<text x="30" y="42" fill="#ffffff" font-family="sans-serif" font-size="24" font-weight="bold">ARA 1202 target attainment — team {d["team"]["attainmentPct"]}%</text>\n'
      +"\n".join(parts)+"\n</svg>\n")
