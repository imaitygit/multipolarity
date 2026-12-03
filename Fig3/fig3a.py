import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3, 3))
# Mode 5
shift = 1.4 - 0.857933
E_ex = np.array([0.861181, 0.860321, 0.859531, 0.858740, 
                 0.857933, 
                 0.857146, 0.856377, 0.855637, 0.854877])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 
                  0.0, 
                  0.02, 0.04, 0.06, 0.08])

plt.plot(Disp, E_ex+shift, marker='*', linestyle='--', 
         color='blue', markersize=8)

plt.yticks([1.396, 1.398, 1.4, 1.402, 1.404],
           [r'-4', r'-2', r'0', r'2', r'4'],
           fontsize=12)
plt.xticks([-0.05, 0.0, 0.05],
           [r'$-0.05$', r'$0.0$', r'$0.05$'], 
           fontsize=12)
plt.ylim(1.395, 1.405)

plt.savefig("Exciton_Phonon_0.0000.png", dpi=300, bbox_inches='tight',
           transparent=True, pad_inches=0.1)
plt.show()
