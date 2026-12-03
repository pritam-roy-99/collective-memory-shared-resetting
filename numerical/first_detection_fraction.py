"""High-precision numerical checks for Fig. 2(c); not interval certificates.
Run from the project root: python numerical/first_detection_fraction.py
Dependencies: mpmath, matplotlib.
"""
from pathlib import Path
import csv
import mpmath as mp
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]

def evaluate(exponent, digits):
    with mp.workdps(digits):
        eta=mp.power(10,-exponent); h=mp.mpf('2.5')
        R={0:mp.mpc(1)}
        for j in range(1,31):
            s=mp.j*j*h; z=s+eta; a=s/z
            F=mp.hyp1f1(a,1,-z)
            kappa=-s*mp.hyp1f1(a+1,2,-z)/F
            R[j]=1+(kappa+s)/eta; R[-j]=mp.conj(R[j])
        for n in range(1,31):
            C=mp.matrix(n)
            for a in range(n):
                for b in range(n):
                    j=b-a; C[a,b]=2*R[j]-R[j-1]-R[j+1]
            ev=mp.eighe(C,eigvals_only=True)
            if ev[0]<0: break
        else: raise RuntimeError('No threshold found')
        u=mp.matrix([mp.sqrt(mp.binomial(n,a)/mp.power(2,n)) for a in range(n+1)])
        D=mp.diag(list(u)); Q=mp.eye(n+1)-u*u.T
        K=mp.matrix([[R[b-a] for b in range(n+1)] for a in range(n+1)])
        A=Q*D*K*D*Q; A=(A+A.H)/2
        vals=mp.eighe(A,eigvals_only=True)
        rate=2*sum(-x for x in vals if x<0)
        ref=eta/2; E=(8+4*eta)*eta**2/(2*mp.exp(-eta)-1)
        return n, float(rate/ref), float(rate/(ref+2*E)), float(rate/(ref-2*E))

def main():
    rows=[]
    for e in range(3,13):
        a=evaluate(e,60); b=evaluate(e,90)
        assert a[0]==b[0] and abs(a[1]-b[1])<1e-12, (e,a,b)
        rows.append((e,*b)); print(e,b,flush=True)
    with (ROOT/'numerical'/'first_detection_fraction.csv').open('w') as f:
        w=csv.writer(f); w.writerow(['minus_log10_eta','N_star_numerical','g_Nstar_over_reference','lower_reference_fraction','upper_reference_fraction']); w.writerows(rows)
    plt.rcParams.update({'font.size':9,'axes.labelsize':10,'xtick.labelsize':9,'ytick.labelsize':9,'pdf.fonttype':42})
    fig,ax=plt.subplots(figsize=(3.25,2.45))
    x=[r[0] for r in rows]; y=[100*r[2] for r in rows]; lo=[100*r[3] for r in rows]; hi=[100*r[4] for r in rows]
    ax.errorbar(x,y,yerr=[[a-b for a,b in zip(y,lo)],[b-a for a,b in zip(y,hi)]],fmt='o',ms=4,capsize=2,color='#184a7b',lw=.8)
    ax.set_yscale('log'); ax.set_xlabel(r'$-\log_{10}\eta$'); ax.set_ylabel(r'$100g_{N_*}/(r\eta/2)$ (%)'); ax.set_xticks([3,5,7,9,12]); ax.grid(alpha=.17,which='major'); ax.set_title(r'$h=2.5$',fontsize=9,pad=3)
    fig.tight_layout(pad=.6); fig.savefig(ROOT/'figures'/'first_detection_fraction_scan.pdf',bbox_inches='tight',pad_inches=.035)
if __name__=='__main__':main()
