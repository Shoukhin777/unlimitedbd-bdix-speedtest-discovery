# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid text")
    return x
from urllib.parse import urlsplit
def origin(s):
    s=text(s,1000)
    if any(ord(c)<=32 or ord(c)==127 for c in s) or "\\" in s:raise ValueError("invalid origin")
    p=urlsplit(s)
    if p.scheme!="https" or not p.hostname or p.username is not None or p.password is not None or p.path not in ("","/") or p.query or p.fragment:raise ValueError("HTTPS root origin required")
    h=p.hostname.lower()
    if not h.isascii():raise ValueError("ASCII hostname required")
    if ":" in h:h="["+h+"]"
    port=p.port or 443
    return "https://"+h+(":"+str(port) if port!=443 else "")
def run(d):
    now=num(d["as_of"]);age=num(d["max_age"],1,86400*365);minimum=num(d["min_mbps"],1,1000000);net=set(d["networks"])
    if not net or not net<={"bdix","ispab-nix","other"}:raise ValueError("invalid network filter")
    good={};denied=[];seen=set();grouped={}
    for x in rows(d["entries"],1000):
        i=ident(x["id"]);url=origin(x["origin"]);source=text(x["source"],300);t=num(x["verified_at"],0,now);cap=num(x["capacity_mbps"],1,1000000);network=x["network"];auth=x["authorized"]
        if i in seen or network not in ("bdix","ispab-nix","other") or type(auth) is not bool:raise ValueError("invalid entry")
        seen.add(i);grouped.setdefault(url,[]).append((i,source,t,cap,network,auth))
    for url,entries in sorted(grouped.items()):
        reasons=[];latest=max(x[2] for x in entries);fresh=[x for x in entries if x[2]==latest]
        signatures={(x[3],x[4],x[5]) for x in fresh}
        i,source,t,cap,network,auth=sorted(fresh)[0]
        if len(signatures)!=1:reasons.append("conflicting_latest_claims")
        if not auth:reasons.append("not_authorized")
        if now-t>age:reasons.append("stale")
        if cap<minimum:reasons.append("declared_capacity_below_target")
        if network not in net:reasons.append("network_not_selected")
        if reasons:denied.append({"id":i,"reasons":reasons})
        else:good[url]={"id":i,"origin":url,"source":source,"verified_at":t,"declared_capacity_mbps":cap,"declared_network":network}
    return {"eligible":sorted(good.values(),key=lambda x:(-x["declared_capacity_mbps"],x["origin"])),"rejected":denied,"distinct_origins":len(grouped)}
