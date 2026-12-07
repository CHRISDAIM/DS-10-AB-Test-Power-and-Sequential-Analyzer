"""Two-arm experiment planner and pre-specified-look demonstration."""
import math
import numpy as np
from scipy.stats import norm, chisquare
from scipy.optimize import brentq
from hillstrom import ingest,ARMS
from common import save
def plan(p, delta, alpha=.05, power=.8, looks=4):
    if not (0 < p < p+delta < 1 and 0 < alpha < 1 and .5 < power < 1 and 1<=looks<=10):
        raise ValueError("provide valid conversion rates, power, alpha and 1–10 looks")
    p1=p+delta
    mid=(p+p1)/2
    n=((norm.ppf(1-alpha/(2*looks))*math.sqrt(2*mid*(1-mid))+norm.ppf(power)*math.sqrt(p*(1-p)+p1*(1-p1)))/delta)**2
    return math.ceil(n)
def read_look(d,alpha,looks):
    n=d.groupby("segment").size().reindex(ARMS)
    a,b=d.groupby("segment").visit.mean().reindex(ARMS)
    zse=math.sqrt(d.visit.mean()*(1-d.visit.mean())*sum(1/n))
    wse=math.sqrt(a*(1-a)/n.iloc[0]+b*(1-b)/n.iloc[1])
    diff=a-b
    p=2*norm.sf(abs(diff)/zse) if zse else 1.
    adj=norm.ppf(1-alpha/(2*looks))*wse
    return {"n":int(n.sum()),"n_treat":int(n.iloc[0]),"n_control":int(n.iloc[1]),"srm_p":float(chisquare(n).pvalue),"absolute_lift":diff,"p_value":p,"adjusted_interval":[diff-adj,diff+adj],"crosses_boundary":bool(p<alpha/looks)}
def main():
    d,p=ingest()
    d=d[d.segment.isin(ARMS)].sample(frac=1,random_state=202).reset_index(drop=True)
    looks=[read_look(d.iloc[:round(len(d)*f)],.05,4) for f in [.25,.5,.75,1]]
    save({"source":p,"arms":ARMS,"outcome":"two-week site visit","looks":looks,"first_crossing":next((i+1 for i,v in enumerate(looks) if v["crosses_boundary"]),None),"fixed_final_analysis":read_look(d,.05,1),
          "example_plans":[{"baseline":p,"minimum_absolute_lift":delta,"fixed_n_per_arm":plan(p,delta,looks=1),"four_look_n_per_arm":plan(p,delta)} for p in [.05,.1,.15,.2] for delta in [.01,.02,.03]],"monitoring":["sample-ratio-mismatch and assignment deduplication before reading outcomes","all exposures must mature through the full two-week window","prespecify windows, metric and stopping rules before launch"]})
if __name__=="__main__": main()
