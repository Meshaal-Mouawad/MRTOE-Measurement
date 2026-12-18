import numpy as np
from scipy.signal import savgol_filter
n, dt, p = 600, 0.1, 100
t = np.arange(n)*dt
w = 2*p+1
kernel = np.ones(w)/w
for T in (np.linspace(50.,25.,n),
          25.+25.*np.exp(-np.arange(n)/90.),
          50.-25.*(t/59.9)**2,
          np.full(n,26.)):
    S = np.convolve(T,kernel,'same')
    N = S/np.convolve(np.ones(n),kernel,'same')
    padded = np.pad(T,p,'reflect')
    R = np.convolve(padded,kernel,'valid')
    D = np.gradient(T,dt)
    F = savgol_filter(T,51,3,deriv=1,
                      delta=dt,mode='interp')
    for V in (D,F):
        H = np.abs(V)>0.05
        scores = []
        for A in (S,N,R):
            M = np.trapezoid((T-A)*H,t)/60
            scores.append(round(float(M),8))
        print(H.sum(),*scores)
