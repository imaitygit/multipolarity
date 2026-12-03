import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3,3))
# Mode 5
E_ex = np.array([0.871801, 0.87188, 0.87197, 0.87207, 
                 0.87212, 
                 0.87220, 0.87226, 0.87238, 0.87244])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 
                  0.0, 
                  0.02, 0.04, 0.06, 0.08])
shift = 1.4 - 0.87212

plt.plot(Disp, E_ex+shift, marker='o', linestyle='-', 
         color='blue')

# Mode 8
E_ex_2 = np.array([0.87141, 0.87173, 0.87194, 0.87210, 
                   0.87212, 
                   0.87211, 0.87194, 0.87174, 0.87141])
Disp_2 = np.array([-0.08, -0.06, -0.04, -0.02, 
                   0.0, 
                   0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_2, E_ex_2+shift, marker='s', linestyle='-', 
         color='orange')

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
